from django.contrib import admin

from .models import Department, Employee, Role


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ("full_name", "dept", "role", "phone", "hire_date", "salary", "bonus")
    list_filter = ("dept", "role")
    search_fields = ("first_name", "last_name", "phone", "dept__name", "role__name")
    list_select_related = ("dept", "role")
    list_per_page = 25
    ordering = ("-id",)

    @admin.display(description="Employee", ordering="first_name")
    def full_name(self, obj):
        return f"{obj.first_name} {obj.last_name}".strip()


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ("name", "location", "employee_total")
    search_fields = ("name", "location")
    list_per_page = 25
    ordering = ("name",)

    @admin.display(description="Employees")
    def employee_total(self, obj):
        return obj.employees.count()


@admin.register(Role)
class RoleAdmin(admin.ModelAdmin):
    list_display = ("name", "employee_total")
    search_fields = ("name",)
    list_per_page = 25
    ordering = ("name",)

    @admin.display(description="Employees")
    def employee_total(self, obj):
        return obj.employees.count()
