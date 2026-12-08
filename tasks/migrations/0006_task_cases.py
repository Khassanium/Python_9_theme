from django.db import migrations, models
import django.db.models.deletion


def mark_existing_unittest(apps, schema_editor):
    Task = apps.get_model("tasks", "Task")
    Task.objects.exclude(test_code="").update(test_mode="unittest")


class Migration(migrations.Migration):

    dependencies = [
        ("tasks", "0005_task_code_template"),
    ]

    operations = [
        migrations.AddField(
            model_name="task",
            name="test_mode",
            field=models.CharField(
                choices=[
                    ("cases", "Кейсы (аргументы → результат)"),
                    ("unittest", "unittest (для сложных случаев)"),
                ],
                default="cases",
                max_length=20,
                verbose_name="Режим проверки",
            ),
        ),
        migrations.AddField(
            model_name="task",
            name="function_name",
            field=models.CharField(
                default="solve",
                help_text="Имя функции из шаблона, которую вызывают тест-кейсы. Например: solve.",
                max_length=100,
                verbose_name="Имя функции",
            ),
        ),
        migrations.AlterField(
            model_name="task",
            name="test_code",
            field=models.TextField(blank=True, verbose_name="Тесты (unittest)"),
        ),
        migrations.CreateModel(
            name="TaskCase",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True,
                        primary_key=True,
                        serialize=False,
                        verbose_name="ID",
                    ),
                ),
                (
                    "input_data",
                    models.TextField(
                        blank=True,
                        help_text="Аргументы функции через запятую. Например: 10, 2",
                        verbose_name="Входные данные",
                    ),
                ),
                (
                    "expected_output",
                    models.TextField(blank=True, verbose_name="Ожидаемый результат"),
                ),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                (
                    "task",
                    models.ForeignKey(
                        on_delete=django.db.models.deletion.CASCADE,
                        related_name="cases",
                        to="tasks.task",
                    ),
                ),
            ],
            options={
                "ordering": ["id"],
            },
        ),
        migrations.RunPython(mark_existing_unittest, migrations.RunPython.noop),
    ]
