import shutil
from unittest import skipUnless

from django.contrib.auth.models import User
from django.test import TestCase, override_settings
from django.urls import reverse

from .judge import run_tests
from .models import Section, Task


class SectionTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user("ivan", password="Str0ngPass!")
        self.section = Section.objects.get()

    def test_home_lists_sections(self):
        self.client.force_login(self.user)
        response = self.client.get(reverse("home"))
        self.assertContains(response, "Базовый Python")

    def test_section_page_requires_login(self):
        url = reverse("section", args=[self.section.slug])
        self.assertRedirects(self.client.get(url), f"{reverse('login')}?next={url}")

    def test_section_page_shows_its_task(self):
        self.client.force_login(self.user)
        response = self.client.get(reverse("section", args=[self.section.slug]))
        self.assertContains(response, "Деление")


class JudgeRestrictionTests(TestCase):
    def test_imports_are_rejected(self):
        result = run_tests("import os\n\ndef solve(a, b):\n    return 0\n", "")
        self.assertEqual(result["status"], "error")
        self.assertIn("импорт", result["details"])

    def test_syntax_error_is_reported(self):
        result = run_tests("def solve(a, b)\n    return 0\n", "")
        self.assertEqual(result["status"], "error")
        self.assertIn("Синтаксическая ошибка", result["details"])


class CheckViewTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user("ivan", password="Str0ngPass!")
        self.task = Task.objects.first()

    def test_requires_login(self):
        response = self.client.post(reverse("check", args=[self.task.id]), {"code": "x"})
        self.assertEqual(response.status_code, 302)

    def test_empty_code_is_rejected(self):
        self.client.force_login(self.user)
        response = self.client.post(reverse("check", args=[self.task.id]), {"code": "  "})
        self.assertEqual(response.json()["status"], "error")


@skipUnless(shutil.which("docker"), "Docker не установлен")
@override_settings(JUDGE_TIMEOUT=2)
class JudgeDockerTests(TestCase):
    def test_division_task(self):
        task = Task.objects.get()
        correct = "def solve(a, b):\n    return None if b == 0 else a / b"
        self.assertEqual(run_tests(correct, task.test_code)["status"], "ok")

        wrong = "def solve(a, b):\n    return a / b"
        result = run_tests(wrong, task.test_code)
        self.assertEqual(result["status"], "fail")
        self.assertIn("division_by_zero", result["details"])

    def test_timeout_is_reported(self):
        code = "def solve(a, b):\n    while True:\n        pass"
        task = Task.objects.get()
        result = run_tests(code, task.test_code)
        self.assertEqual(result["status"], "error")
        self.assertIn("время", result["details"])

    def test_early_exit_is_not_success(self):
        task = Task.objects.get()
        result = run_tests("raise SystemExit(0)\n", task.test_code)
        self.assertEqual(result["status"], "fail")
