from django.db import migrations

DESCRIPTION = """Напиши функцию solve(a, b), которая возвращает результат деления a на b.

Если b равно нулю, верни None.

Примеры:
solve(10, 2) → 5
solve(5, 0) → None"""

STARTER_CODE = """def solve(a, b):
    ..."""

TEST_CODE = """import unittest

from solution import solve


class TestSolve(unittest.TestCase):
    def test_positive(self):
        self.assertEqual(solve(10, 2), 5)

    def test_negative(self):
        self.assertEqual(solve(-8, 2), -4)

    def test_non_integer_result(self):
        self.assertEqual(solve(7, 2), 3.5)

    def test_division_by_zero(self):
        self.assertIsNone(solve(5, 0))


if __name__ == "__main__":
    unittest.main()
"""


def create_division_task(apps, schema_editor):
    Task = apps.get_model("tasks", "Task")
    Task.objects.create(
        title="Деление",
        description=DESCRIPTION,
        starter_code=STARTER_CODE,
        test_code=TEST_CODE,
    )


def delete_division_task(apps, schema_editor):
    Task = apps.get_model("tasks", "Task")
    Task.objects.filter(title="Деление").delete()


class Migration(migrations.Migration):
    dependencies = [
        ("tasks", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(create_division_task, delete_division_task),
    ]
