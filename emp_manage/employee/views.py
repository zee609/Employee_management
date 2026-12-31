from decimal import Decimal, InvalidOperation

from bson import ObjectId
from bson.errors import InvalidId
from django.shortcuts import get_object_or_404, redirect, render
from django.db import IntegrityError
from rest_framework import status, viewsets
from rest_framework.exceptions import ValidationError
from rest_framework.response import Response

from .models import Department, Employee, Role
from .serializers import DepartmentSerializer, EmployeeSerializer, RoleSerializer


def all_add_emp(request):
    employees = Employee.objects.select_related("dept", "role").order_by("-id")
    return render(request, "all_emp.html", {"emps": employees})


def add_emp(request):
    context = {
        "departments": Department.objects.all().order_by("name"),
        "roles": Role.objects.all().order_by("name"),
    }
    if request.method == "POST":
        first_name = request.POST.get("first_name", "").strip()
        last_name = request.POST.get("last_name", "").strip()
        dept_name = request.POST.get("dept_name", "").strip()
        dept_location = request.POST.get("dept_location", "").strip()
        role_name = request.POST.get("role_name", "").strip()
        salary_raw = request.POST.get("salary", "0").strip() or "0"
        bonus_raw = request.POST.get("bonus", "0").strip() or "0"
        if not all((first_name, dept_name, role_name)):
            context["error"] = "First name, department, and role are required."
        else:
            try:
                salary = Decimal(salary_raw)
                bonus = Decimal(bonus_raw)
                if salary < 0 or bonus < 0:
                    raise InvalidOperation
            except (InvalidOperation, ValueError):
                context["error"] = "Salary and bonus must be valid non-negative amounts."
            else:
                dept, _ = Department.objects.get_or_create(
                    name=dept_name, defaults={"location": dept_location}
                )
                role, _ = Role.objects.get_or_create(name=role_name)
                Employee.objects.create(
                    first_name=first_name,
                    last_name=last_name,
                    dept=dept,
                    role=role,
                    phone=request.POST.get("phone", "").strip(),
                    hire_date=request.POST.get("hire_date") or None,
                    salary=salary,
                    bonus=bonus,
                )
                return redirect("all_add_emp")
    return render(request, "emp_add.html", context)


def remove_emp(request, emp_id=None):
    if request.method == "POST" and emp_id:
        get_object_or_404(Employee, pk=emp_id).delete()
        return redirect("remove_emp")
    employees = Employee.objects.select_related("dept", "role").order_by("-id")
    return render(request, "remove_emp.html", {"emps": employees})


def filter_emp(request):
    employees = Employee.objects.select_related("dept", "role").order_by("-id")
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        dept = request.POST.get("dept", "").strip()
        role = request.POST.get("role", "").strip()
        if name:
            employees = employees.filter(first_name__icontains=name) | employees.filter(last_name__icontains=name)
        if dept:
            employees = employees.filter(dept__name__icontains=dept)
        if role:
            employees = employees.filter(role__name__icontains=role)
    return render(request, "filter.html", {"emps": employees, "searched": request.method == "POST"})


class ObjectIdValidationMixin:
    """Validates 24-hex MongoDB ObjectIds on detail lookups and nested FK filters."""

    def _validate_object_id(self, value: str, field_name: str = "id") -> ObjectId:
        if not isinstance(value, str) or not ObjectId.is_valid(value):
            raise ValidationError({field_name: f"Invalid MongoDB ObjectId: '{value}'."})
        try:
            return ObjectId(value)
        except InvalidId as exc:
            raise ValidationError({field_name: f"Invalid MongoDB ObjectId: '{value}'."}) from exc

    def get_object(self):
        lookup_url_kwarg = self.lookup_url_kwarg or self.lookup_field
        lookup_value = self.kwargs.get(lookup_url_kwarg)
        if lookup_value is not None:
            self._validate_object_id(lookup_value, field_name=self.lookup_field)
        return super().get_object()

    def create(self, request, *args, **kwargs):
        try:
            return super().create(request, *args, **kwargs)
        except IntegrityError as exc:
            return Response(
                {"detail": "Database constraint error.", "error": str(exc)},
                status=status.HTTP_400_BAD_REQUEST,
            )


class DepartmentViewSet(ObjectIdValidationMixin, viewsets.ModelViewSet):
    queryset = Department.objects.all().order_by("name")
    serializer_class = DepartmentSerializer


class RoleViewSet(ObjectIdValidationMixin, viewsets.ModelViewSet):
    queryset = Role.objects.all().order_by("name")
    serializer_class = RoleSerializer


class EmployeeViewSet(ObjectIdValidationMixin, viewsets.ModelViewSet):
    serializer_class = EmployeeSerializer

    def get_queryset(self):
        queryset = Employee.objects.select_related("dept", "role").order_by("-id")

        dept_id = self.request.query_params.get("dept")
        if dept_id:
            self._validate_object_id(dept_id, field_name="dept")
            queryset = queryset.filter(dept_id=ObjectId(dept_id))

        role_id = self.request.query_params.get("role")
        if role_id:
            self._validate_object_id(role_id, field_name="role")
            queryset = queryset.filter(role_id=ObjectId(role_id))

        return queryset


#authenticate
