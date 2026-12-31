from django.contrib import admin
from django.urls import reverse

from .models import Department, Employee, Role


class OperationsAdminSite(admin.AdminSite):
    site_header = "Employee Management"
    site_title = "Employee Management Admin"
    index_title = "Overview"
    index_template = "admin/ops_index.html"

    def index(self, request, extra_context=None):
        context = {
            "employee_count": Employee.objects.count(),
            "department_count": Department.objects.count(),
            "role_count": Role.objects.count(),
            "recent_employees": Employee.objects.select_related("dept", "role").order_by("-id")[:5],
            "department_stats": [
                {"department": department, "count": department.employees.count()}
                for department in Department.objects.all().order_by("name")[:6]
            ],
            "employee_list_url": reverse("admin:employee_employee_changelist"),
            "employee_add_url": reverse("admin:employee_employee_add"),
            "department_list_url": reverse("admin:employee_department_changelist"),
            "role_list_url": reverse("admin:employee_role_changelist"),
        }
        if extra_context:
            context.update(extra_context)
        return super().index(request, context)
