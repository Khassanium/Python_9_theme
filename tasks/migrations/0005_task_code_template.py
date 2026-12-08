from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("tasks", "0004_python_section"),
    ]

    operations = [
        migrations.AddField(
            model_name="task",
            name="code_template",
            field=models.TextField(
                default="{code}",
                help_text="Неизменяемая часть задания. Вместо {code} подставится код студента.",
                verbose_name="Шаблон кода",
            ),
        ),
        migrations.AlterField(
            model_name="task",
            name="starter_code",
            field=models.TextField(blank=True, verbose_name="Начальный код студента"),
        ),
    ]
