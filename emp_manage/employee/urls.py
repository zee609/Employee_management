from django.urls import include, path
from rest_framework.routers import DefaultRouter

from . import views
from .views import DepartmentViewSet, EmployeeViewSet, RoleViewSet

router = DefaultRouter()
router.register(r"departments", DepartmentViewSet, basename="department")
router.register(r"roles", RoleViewSet, basename="role")
router.register(r"employees", EmployeeViewSet, basename="employee")

urlpatterns = [
    path("", views.login, name="home"),
    path("all_add_emp/", views.all_add_emp, name="all_add_emp"),
    path("add_emp/", views.add_emp, name="add_emp"),
    path("remove_emp/", views.remove_emp, name="remove_emp"),
    path("remove_emp/<str:emp_id>/", views.remove_emp, name="remove_emp_by_id"),
    path("filter_emp/", views.filter_emp, name="filter_emp"),
    path("api/", include(router.urls)),
    path("register", views.register, name="register"),
    path("login", views.login, name="login"),
    path("logout", views.logout, name="logout"),
]
