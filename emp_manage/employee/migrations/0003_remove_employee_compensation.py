from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ("employee", "0002_remove_employee_metadata_remove_employee_tags"),
    ]

    operations = [
        migrations.RemoveField(
            model_name="employee",
            name="compensation",
        ),
        migrations.DeleteModel(
            name="Compensation",
        ),
    ]
