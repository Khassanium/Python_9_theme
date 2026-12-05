from django.db import migrations, models
import django.db.models.deletion


def create_python_section(apps, schema_editor):
    Section = apps.get_model("tasks", "Section")
    Task = apps.get_model("tasks", "Task")
    section, _ = Section.objects.get_or_create(
        slug="python",
        defaults={"name": "Базовый Python", "order": 1},
    )
    Task.objects.filter(section__isnull=True).update(section=section)


def remove_python_section(apps, schema_editor):
    Task = apps.get_model("tasks", "Task")
    Task.objects.update(section=None)
    apps.get_model("tasks", "Section").objects.filter(slug="python").delete()


class Migration(migrations.Migration):
    dependencies = [
        ("tasks", "0003_section_task_section"),
    ]

    operations = [
        migrations.RunPython(create_python_section, remove_python_section),
        migrations.AlterField(
            model_name="task",
            name="section",
            field=models.ForeignKey(
                on_delete=django.db.models.deletion.CASCADE,
                related_name="tasks",
                to="tasks.section",
            ),
        ),
    ]
