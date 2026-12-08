import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .forms import TaskCaseForm, TaskForm
from .judge import CASE_RUNNER, _restriction_error, run_tests
from .models import Section, Task, TaskCase


class TaskCodeTests(TestCase):
    def setUp(self):
        self.section = Section.objects.create(name="Тест", slug="test")
        self.task = Task.objects.create(
            section=self.section,
            title="Задача",
            description="Описание",
            code_template="import math\n\ndef solve(a, b):\n{code}",
            starter_code="    return a + b",
            test_code="import unittest\n",
        )

    def test_build_code_replaces_placeholder(self):
        self.assertEqual(
            self.task.build_code("    return a + b"),
            "import math\n\ndef solve(a, b):\n    return a + b",
        )

    def test_template_parts(self):
        self.assertEqual(self.task.template_prefix, "import math\n\ndef solve(a, b):\n")
        self.assertEqual(self.task.template_suffix, "")


class TaskFormTests(TestCase):
    def setUp(self):
        self.section = Section.objects.create(name="Тест", slug="test")
        self.data = {
            "section": self.section.pk,
            "title": "Задача",
            "description": "Описание",
            "code_template": "{code}",
            "starter_code": "",
            "test_mode": Task.MODE_CASES,
            "function_name": "solve",
            "test_code": "",
        }

    def test_form_requires_placeholder(self):
        form = TaskForm({**self.data, "code_template": "def solve():\n    pass"})
        self.assertFalse(form.is_valid())
        self.assertIn("code_template", form.errors)

    def test_form_rejects_two_placeholders(self):
        form = TaskForm({**self.data, "code_template": "{code}\n{code}"})
        self.assertFalse(form.is_valid())

    def test_form_accepts_valid_task(self):
        form = TaskForm(self.data)
        self.assertTrue(form.is_valid())

    def test_unittest_mode_requires_test_code(self):
        form = TaskForm({**self.data, "test_mode": Task.MODE_UNITTEST})
        self.assertFalse(form.is_valid())
        self.assertIn("test_code", form.errors)

    def test_function_name_must_be_identifier(self):
        form = TaskForm({**self.data, "function_name": "not a name"})
        self.assertFalse(form.is_valid())
        self.assertIn("function_name", form.errors)


class TaskCaseFormTests(TestCase):
    def test_valid_arguments(self):
        form = TaskCaseForm({"input_data": "10, 2", "expected_output": "5"})
        self.assertTrue(form.is_valid())

    def test_lambda_arguments(self):
        form = TaskCaseForm(
            {"input_data": "lambda x: x - 2, 0, 5", "expected_output": "2"}
        )
        self.assertTrue(form.is_valid())

    def test_empty_arguments_allowed(self):
        form = TaskCaseForm({"input_data": "", "expected_output": "42"})
        self.assertTrue(form.is_valid())

    def test_bad_syntax_rejected(self):
        form = TaskCaseForm({"input_data": "10,", "expected_output": "5"})
        self.assertFalse(form.is_valid())
        self.assertIn("input_data", form.errors)


class CabinetAccessTests(TestCase):
    def setUp(self):
        self.student = User.objects.create_user("student", password="pass12345")
        self.staff = User.objects.create_user(
            "staff", password="pass12345", is_staff=True
        )

    def test_anonymous_redirected_to_login(self):
        response = self.client.get(reverse("manage_tasks"))
        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse("login"), response.url)

    def test_student_redirected_to_login(self):
        self.client.force_login(self.student)
        response = self.client.get(reverse("manage_tasks"))
        self.assertEqual(response.status_code, 302)

    def test_staff_can_open_cabinet(self):
        self.client.force_login(self.staff)
        response = self.client.get(reverse("manage_tasks"))
        self.assertEqual(response.status_code, 200)


class CabinetViewTests(TestCase):
    def setUp(self):
        self.section = Section.objects.create(name="Тест", slug="test")
        self.staff = User.objects.create_user(
            "staff", password="pass12345", is_staff=True
        )
        self.client.force_login(self.staff)
        self.data = {
            "section": self.section.pk,
            "title": "Новая задача",
            "description": "Описание",
            "code_template": "{code}",
            "starter_code": "",
            "test_mode": Task.MODE_CASES,
            "function_name": "solve",
            "test_code": "",
        }

    def test_create_form_opens(self):
        response = self.client.get(reverse("task_create"))
        self.assertEqual(response.status_code, 200)

    def test_staff_can_create_task(self):
        response = self.client.post(reverse("task_create"), self.data)
        task = Task.objects.get(title="Новая задача")
        self.assertRedirects(response, reverse("task_cases", args=[task.pk]))

    def test_staff_can_delete_task(self):
        task = Task.objects.create(section=self.section, title="Удалить", description="")
        response = self.client.post(reverse("task_delete", args=[task.pk]))
        self.assertRedirects(response, reverse("manage_tasks"))
        self.assertFalse(Task.objects.filter(pk=task.pk).exists())

    def test_cases_page_opens(self):
        task = Task.objects.create(section=self.section, title="Кейсы", description="")
        response = self.client.get(reverse("task_cases", args=[task.pk]))
        self.assertEqual(response.status_code, 200)

    def test_staff_can_add_case(self):
        task = Task.objects.create(section=self.section, title="Кейсы", description="")
        response = self.client.post(
            reverse("task_cases", args=[task.pk]),
            {"input_data": "10, 2", "expected_output": "5"},
        )
        self.assertRedirects(response, reverse("task_cases", args=[task.pk]))
        self.assertTrue(task.cases.filter(input_data="10, 2").exists())

    def test_staff_can_delete_case(self):
        task = Task.objects.create(section=self.section, title="Кейсы", description="")
        case = TaskCase.objects.create(
            task=task, input_data="10, 2", expected_output="5"
        )
        response = self.client.post(reverse("case_delete", args=[case.pk]))
        self.assertRedirects(response, reverse("task_cases", args=[task.pk]))
        self.assertFalse(TaskCase.objects.filter(pk=case.pk).exists())


class SectionPageTests(TestCase):
    def setUp(self):
        self.section = Section.objects.create(name="Тест", slug="test")
        self.task = Task.objects.create(
            section=self.section,
            title="Задача",
            description="Описание",
            code_template="import math\n\ndef solve(a, b):\n{code}",
            starter_code="    return a + b",
            test_code="",
        )
        self.student = User.objects.create_user("student", password="pass12345")
        self.client.force_login(self.student)

    def test_template_parts_are_shown(self):
        response = self.client.get(reverse("section", args=[self.section.slug]))
        self.assertContains(response, "import math")
        self.assertContains(response, "def solve(a, b):")
        self.assertContains(response, "return a + b")


class CaseRunnerTests(TestCase):
    def run_runner(self, solution_code, cases, function="solve"):
        with tempfile.TemporaryDirectory() as tmp:
            Path(tmp, "solution.py").write_text(solution_code, encoding="utf-8")
            Path(tmp, "cases.json").write_text(
                json.dumps(
                    {"function": function, "cases": cases}, ensure_ascii=False
                ),
                encoding="utf-8",
            )
            Path(tmp, "run_cases.py").write_text(CASE_RUNNER, encoding="utf-8")
            return subprocess.run(
                [sys.executable, "run_cases.py"],
                cwd=tmp,
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                env={**os.environ, "PYTHONIOENCODING": "utf-8"},
            )

    def test_success(self):
        process = self.run_runner(
            "def solve(a, b):\n    return a + b\n",
            [{"input": "2, 3", "output": "5"}],
        )
        self.assertEqual(process.returncode, 0)
        self.assertIn("Тест 1: ок", process.stdout)

    def test_failure(self):
        process = self.run_runner(
            "def solve(a, b):\n    return a - b\n",
            [{"input": "2, 3", "output": "5"}],
        )
        self.assertEqual(process.returncode, 1)
        self.assertIn("провал", process.stdout)

    def test_float_tolerance(self):
        process = self.run_runner(
            "def solve():\n    return 2.0000000001\n",
            [{"input": "", "output": "2"}],
        )
        self.assertEqual(process.returncode, 0)

    def test_lambda_and_math(self):
        process = self.run_runner(
            "import math\n\ndef find_root(f, a, b):\n    return math.pi / 2\n",
            [{"input": "lambda x: math.cos(x), 0, 3", "output": "1.5707963267948966"}],
            function="find_root",
        )
        self.assertEqual(process.returncode, 0)

    def test_missing_function(self):
        process = self.run_runner(
            "def other():\n    pass\n", [{"input": "", "output": "1"}]
        )
        self.assertEqual(process.returncode, 1)
        self.assertIn("нет функции", process.stdout)

    def test_no_cases(self):
        process = self.run_runner("def solve():\n    pass\n", [])
        self.assertEqual(process.returncode, 1)
        self.assertIn("нет тест-кейсов", process.stdout)

    def test_exception_reported(self):
        process = self.run_runner(
            "def solve(a, b):\n    return a / b\n",
            [{"input": "1, 0", "output": "0.5"}],
        )
        self.assertEqual(process.returncode, 1)
        self.assertIn("ZeroDivisionError", process.stdout)


class JudgeRestrictionTests(TestCase):
    def setUp(self):
        self.section = Section.objects.create(name="Тест", slug="test")

    def test_import_rejected(self):
        self.assertIn("импорт", _restriction_error("import os"))
        self.assertIn("импорт", _restriction_error("    import os"))

    def test_body_fragment_allowed(self):
        # Отступы и return из тела функции не должны считаться ошибкой.
        self.assertIsNone(_restriction_error("    return 1"))
        self.assertIsNone(
            _restriction_error("    if b == 0:\n        return None\n    return a / b")
        )

    def test_template_without_placeholder(self):
        task = Task(
            section=self.section,
            title="Задача",
            description="",
            code_template="def solve():\n    pass",
        )
        result = run_tests("x = 1", task)
        self.assertEqual(result["status"], "error")

    def test_cases_mode_without_cases(self):
        task = Task.objects.create(
            section=self.section,
            title="Задача",
            description="",
            code_template="{code}",
            test_mode=Task.MODE_CASES,
        )
        result = run_tests("def solve():\n    pass", task)
        self.assertEqual(result["status"], "error")
        self.assertIn("кейсов", result["details"])

    def test_unittest_mode_without_tests(self):
        task = Task.objects.create(
            section=self.section,
            title="Задача",
            description="",
            code_template="{code}",
            test_mode=Task.MODE_UNITTEST,
            test_code="",
        )
        result = run_tests("def solve():\n    pass", task)
        self.assertEqual(result["status"], "error")
        self.assertIn("unittest", result["details"])
