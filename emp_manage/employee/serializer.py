"""Backward compatible imports; serializers live in :mod:`employee.serializers`."""

from .serializers import (  # noqa: F401
    DepartmentSerializer,
    EmployeeSerializer,
    RoleSerializer,
)
