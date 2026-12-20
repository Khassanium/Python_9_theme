import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path
from unittest.mock import patch

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .forms import TaskCaseForm, TaskForm
from .judge import (
    CASE_RUNNER,
    _docker_command,
    _restriction_error,
    _run_cases,
    run_tests,
)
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

    def test_build_code_uses_several_fragments_in_order(self):
        task = Task(
            section=self.section,
            title="Две функции",
            description="",
            code_template="def first():\n{code}\n\ndef second():\n{code}\n",
        )
        self.assertEqual(
            task.build_code(["    return 1", "    return 2"]),
            "def first():\n    return 1\n\ndef second():\n    return 2\n",
        )

    def test_build_code_rejects_wrong_fragment_count(self):
        task = Task(
            section=self.section,
            title="Две функции",
            description="",
            code_template="{code}\n{code}",
        )
        with self.assertRaises(ValueError):
            task.build_code(["только один"])

    def test_editor_blocks_alternate_fixed_and_student_parts(self):
        task = Task(
            section=self.section,
            title="Две функции",
            description="",
            code_template="def first():\n{code}\n\ndef second():\n{code}\n",
            starter_code="    pass\n# ---\n    return 2",
        )
        self.assertEqual(
            task.editor_blocks(),
            [
                {"type": "fixed", "text": "def first():\n"},
                {"type": "slot", "number": 1, "text": "    pass"},
                {"type": "fixed", "text": "\n\ndef second():\n"},
                {"type": "slot", "number": 2, "text": "    return 2"},
                {"type": "fixed", "text": "\n"},
            ],
        )

    def test_starter_without_separator_goes_to_first_slot(self):
        task = Task(
            section=self.section,
            title="Две функции",
            description="",
            code_template="{code}\n{code}",
            starter_code="    pass",
        )
        self.assertEqual(task.starter_parts(), ["    pass", ""])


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
            "memory_limit": 128,
            "time_limit": 5,
            "test_code": "",
        }

    def test_form_requires_placeholder(self):
        form = TaskForm({**self.data, "code_template": "def solve():\n    pass"})
        self.assertFalse(form.is_valid())
        self.assertIn("code_template", form.errors)

    def test_form_accepts_several_placeholders(self):
        form = TaskForm({**self.data, "code_template": "def a():\n{code}\n\ndef b():\n{code}"})
        self.assertTrue(form.is_valid())

    def test_form_accepts_valid_task(self):
        form = TaskForm(self.data)
        self.assertTrue(form.is_valid())

    def test_form_accepts_starter_parts_for_each_placeholder(self):
        form = TaskForm(
            {
                **self.data,
                "code_template": "{code}\n{code}",
                "starter_code": "    pass\n# ---\n    pass",
            }
        )
        self.assertTrue(form.is_valid())

    def test_form_rejects_wrong_number_of_starter_parts(self):
        form = TaskForm(
            {
                **self.data,
                "code_template": "{code}\n{code}",
                "starter_code": "    pass\n# ---\n    pass\n# ---\n    pass",
            }
        )
        self.assertFalse(form.is_valid())
        self.assertIn("starter_code", form.errors)

    def test_unittest_mode_requires_test_code(self):
        form = TaskForm({**self.data, "test_mode": Task.MODE_UNITTEST})
        self.assertFalse(form.is_valid())
        self.assertIn("test_code", form.errors)

    def test_form_has_no_function_name(self):
        form = TaskForm(self.data)
        self.assertNotIn("function_name", form.fields)

    def test_form_accepts_custom_limits(self):
        form = TaskForm({**self.data, "memory_limit": 512, "time_limit": 10})
        self.assertTrue(form.is_valid())
        self.assertEqual(form.cleaned_data["memory_limit"], 512)
        self.assertEqual(form.cleaned_data["time_limit"], 10)

    def test_form_rejects_too_small_memory_limit(self):
        form = TaskForm({**self.data, "memory_limit": 16})
        self.assertFalse(form.is_valid())
        self.assertIn("memory_limit", form.errors)

    def test_form_rejects_too_large_time_limit(self):
        form = TaskForm({**self.data, "time_limit": 120})
        self.assertFalse(form.is_valid())
        self.assertIn("time_limit", form.errors)


class TaskCaseFormTests(TestCase):
    def test_valid_arguments(self):
        form = TaskCaseForm({"input_data": "10, 2", "expected_output": "5"})
        self.assertTrue(form.is_valid())

    def test_valid_function_name(self):
        form = TaskCaseForm(
            {
                "function_name": "add",
                "input_data": "10, 2",
                "expected_output": "12",
            }
        )
        self.assertTrue(form.is_valid())

    def test_invalid_function_name_rejected(self):
        form = TaskCaseForm(
            {
                "function_name": "not a function",
                "input_data": "10, 2",
                "expected_output": "12",
            }
        )
        self.assertFalse(form.is_valid())
        self.assertIn("function_name", form.errors)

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
            "memory_limit": 128,
            "time_limit": 5,
            "test_code": "",
        }

    def test_create_form_opens(self):
        response = self.client.get(reverse("task_create"))
        self.assertEqual(response.status_code, 200)
        self.assertNotContains(response, 'name="function_name"')
        self.assertContains(response, 'id="test-code-field"')
        self.assertContains(response, 'id="test-code-field" hidden')
        self.assertContains(response, "js/task_form.js")
        self.assertContains(response, "js/code_editor.js")

    def test_unittest_field_is_visible_for_unittest_task(self):
        task = Task.objects.create(
            section=self.section,
            title="Тесты",
            description="",
            test_mode=Task.MODE_UNITTEST,
            test_code="import unittest\n",
        )
        response = self.client.get(reverse("task_edit", args=[task.pk]))
        self.assertContains(response, 'class="form-field" id="test-code-field">')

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
        self.assertContains(response, "js/code_editor.js")

    def test_staff_can_add_case(self):
        task = Task.objects.create(section=self.section, title="Кейсы", description="")
        response = self.client.post(
            reverse("task_cases", args=[task.pk]),
            {
                "function_name": "divide",
                "input_data": "10, 2",
                "expected_output": "5",
            },
        )
        self.assertRedirects(response, reverse("task_cases", args=[task.pk]))
        self.assertTrue(
            task.cases.filter(function_name="divide", input_data="10, 2").exists()
        )

    def test_cases_page_shows_function_name(self):
        task = Task.objects.create(
            section=self.section,
            title="Кейсы",
            description="",
            function_name="main_function",
        )
        TaskCase.objects.create(
            task=task,
            function_name="helper",
            input_data="2",
            expected_output="4",
        )
        TaskCase.objects.create(
            task=task,
            input_data="3",
            expected_output="9",
        )
        response = self.client.get(reverse("task_cases", args=[task.pk]))
        self.assertContains(response, "helper")
        self.assertContains(response, "main_function")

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

    def test_several_code_fields_are_shown_in_order(self):
        section = Section.objects.create(name="Несколько полей", slug="multi")
        task = Task.objects.create(
            section=section,
            title="Две функции",
            description="",
            code_template="def first():\n{code}\n\ndef second():\n{code}\n",
            starter_code="    return 1\n# ---\n    return 2",
        )
        response = self.client.get(reverse("section", args=[section.slug]))
        html = response.content.decode()
        self.assertEqual(html.count('name="code"'), 2)
        self.assertEqual(html.count('class="code-editor"'), 2)
        self.assertContains(response, "js/code_editor.js")
        self.assertContains(response, 'wrap="off"')
        self.assertLess(html.index("def first():"), html.index('id="code-%s-1"' % task.id))
        self.assertLess(
            html.index('id="code-%s-1"' % task.id),
            html.index("def second():"),
        )
        self.assertLess(
            html.index("def second():"),
            html.index('id="code-%s-2"' % task.id),
        )
        self.assertContains(response, "return 1")
        self.assertContains(response, "return 2")

    def test_check_accepts_several_code_fragments(self):
        task = Task.objects.create(
            section=self.section,
            title="Два фрагмента",
            description="",
            code_template="{code}\n{code}",
            test_mode=Task.MODE_CASES,
        )
        response = self.client.post(
            reverse("check", args=[task.pk]),
            {"code": ["x = 1", "import os"]},
        )
        self.assertEqual(response.json()["status"], "error")
        self.assertIn("Фрагмент 2", response.json()["details"])
        self.assertIn("импорт", response.json()["details"])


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

    def test_cases_can_call_different_functions(self):
        process = self.run_runner(
            "def add(a, b):\n    return a + b\n\n"
            "def multiply(a, b):\n    return a * b\n",
            [
                {"function": "add", "input": "2, 3", "output": "5"},
                {"function": "multiply", "input": "2, 3", "output": "6"},
            ],
            function="solve",
        )
        self.assertEqual(process.returncode, 0)
        self.assertIn("Тест 1: ок", process.stdout)
        self.assertIn("Тест 2: ок", process.stdout)

    def test_case_without_function_uses_task_function(self):
        process = self.run_runner(
            "def solve(a, b):\n    return a + b\n",
            [
                {"input": "2, 3", "output": "5"},
                {"function": "solve", "input": "4, 5", "output": "9"},
            ],
        )
        self.assertEqual(process.returncode, 0)
        self.assertIn("Тест 1: ок", process.stdout)
        self.assertIn("Тест 2: ок", process.stdout)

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


class RunCasesConfigTests(TestCase):
    def test_cases_use_own_function_or_task_default(self):
        section = Section.objects.create(name="Тест", slug="test")
        task = Task.objects.create(
            section=section,
            title="Несколько функций",
            description="",
            function_name="solve",
            memory_limit=256,
            time_limit=10,
        )
        TaskCase.objects.create(
            task=task,
            function_name="helper",
            input_data="2",
            expected_output="4",
        )
        TaskCase.objects.create(task=task, input_data="3", expected_output="9")

        captured = {}

        def fake_run_container(tmp, name, command, memory_limit, time_limit):
            captured["memory_limit"] = memory_limit
            captured["time_limit"] = time_limit
            config_path = Path(tmp, "cases.json")
            captured.update(json.loads(config_path.read_text(encoding="utf-8")))
            return subprocess.CompletedProcess(command, 0, stdout="", stderr=""), None

        with patch("tasks.judge._run_container", side_effect=fake_run_container):
            result = _run_cases("def solve():\n    pass\n", task)

        self.assertEqual(result["status"], "ok")
        self.assertEqual(captured["memory_limit"], 256)
        self.assertEqual(captured["time_limit"], 10)
        self.assertEqual(captured["function"], "solve")
        self.assertEqual(
            [case["function"] for case in captured["cases"]],
            ["helper", "solve"],
        )

    def test_docker_command_uses_task_limits(self):
        command = _docker_command(
            "C:/tmp", "judge_test", ["python", "solution.py"], 512, 12
        )
        self.assertEqual(command[command.index("--memory") + 1], "512m")
        self.assertEqual(command[command.index("timeout") + 1], "12")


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

    def test_import_in_second_fragment_rejected(self):
        task = Task(
            section=self.section,
            title="Задача",
            description="",
            code_template="{code}\n{code}",
        )
        result = run_tests(["x = 1", "import os"], task)
        self.assertEqual(result["status"], "error")
        self.assertIn("Фрагмент 2", result["details"])
        self.assertIn("импорт", result["details"])

    def test_wrong_fragment_count_rejected(self):
        task = Task(
            section=self.section,
            title="Задача",
            description="",
            code_template="{code}\n{code}",
        )
        result = run_tests(["только один"], task)
        self.assertEqual(result["status"], "error")
        self.assertIn("Количество фрагментов", result["details"])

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
