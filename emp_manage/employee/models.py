from django.db import models
from django_mongodb_backend.fields import ObjectIdAutoField


class Department(models.Model):
    id = ObjectIdAutoField(primary_key=True)
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return self.name


class Role(models.Model):
    id = ObjectIdAutoField(primary_key=True)
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Employee(models.Model):
    id = ObjectIdAutoField(primary_key=True)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100, blank=True)
    dept = models.ForeignKey(Department, on_delete=models.CASCADE, related_name="employees")
    role = models.ForeignKey(Role, on_delete=models.CASCADE, related_name="employees")
    salary = models.IntegerField(default=0)
    bonus = models.IntegerField(default=0)
    phone = models.CharField(max_length=20, blank=True)
    hire_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.phone})"
