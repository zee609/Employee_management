from django.apps import AppConfig


class EmployeeConfig(AppConfig):
    default_auto_field = 'django_mongodb_backend.fields.ObjectIdAutoField'
    name = 'employee'
