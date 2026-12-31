from bson import ObjectId
from rest_framework import serializers

from .models import Department, Employee, Role


class ObjectIdRelatedField(serializers.PrimaryKeyRelatedField):
    """Resolve MongoDB foreign keys without leaking backend conversion errors."""

    def to_internal_value(self, data):
        if not isinstance(data, str) or not ObjectId.is_valid(data):
            self.fail("does_not_exist", pk_value=data)
        return super().to_internal_value(ObjectId(data))

    def to_representation(self, value):
        return str(value.pk if hasattr(value, "pk") else value)


class DepartmentSerializer(serializers.ModelSerializer):
    id = serializers.CharField(read_only=True)

    class Meta:
        model = Department
        fields = ["id", "name", "location"]


class RoleSerializer(serializers.ModelSerializer):
    id = serializers.CharField(read_only=True)

    class Meta:
        model = Role
        fields = ["id", "name"]


class EmployeeSerializer(serializers.ModelSerializer):
    id = serializers.CharField(read_only=True)
    dept = ObjectIdRelatedField(queryset=Department.objects.all())
    role = ObjectIdRelatedField(queryset=Role.objects.all())

    class Meta:
        model = Employee
        fields = [
            "id",
            "first_name",
            "last_name",
            "dept",
            "role",
            "phone",
            "hire_date",
            "salary",
            "bonus",
        ]
        read_only_fields = ["id"]
