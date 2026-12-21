from unittest.mock import patch

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Section, Submission, Task


def fake_result(status, details=""):
    return patch("tasks.views.run_tests", return_value={"status": status, "details": details})


class SubmissionRecordingTests(TestCase):
    def setUp(self):
        self.section = Section.objects.create(name="Основы", slug="basics")
        self.task = Task.objects.create(
            section=self.section,
            title="Сумма",
            description="",
            code_template="def solve(a, b):\n{code}",
        )
        self.student = User.objects.create_user("student", password="pass12345")
        self.client.force_login(self.student)
        self.url = reverse("check", args=[self.task.id])

    def test_failed_attempt_is_saved(self):
        with fake_result("fail", "Тест 1: провал"):
            data = self.client.post(self.url, {"code": "    return a - b"}).json()

        submission = Submission.objects.get()
        self.assertEqual(submission.user, self.student)
        self.assertEqual(submission.task, self.task)
        self.assertEqual(submission.status, Submission.STATUS_FAIL)
        self.assertEqual(submission.code, "    return a - b")
        self.assertEqual(submission.details, "Тест 1: провал")
        self.assertEqual(data["attempts"], 1)
        self.assertFalse(data["solved"])

    def test_solved_flag_stays_after_later_failure(self):
        with fake_result("ok", "Все тесты пройдены."):
            self.client.post(self.url, {"code": "    return a + b"})
        with fake_result("fail"):
            data = self.client.post(self.url, {"code": "    return 0"}).json()

        self.assertEqual(data["attempts"], 2)
        self.assertTrue(data["solved"])

    def test_several_fragments_are_joined_with_separator(self):
        with fake_result("ok"):
            self.client.post(self.url, {"code": ["    a = 1", "    b = 2"]})

        code = Submission.objects.get().code
        self.assertEqual(code, "    a = 1\n# ---\n    b = 2")
        self.assertEqual(Task.split_starter_code(code), ["    a = 1", "    b = 2"])

    def test_unavailable_check_is_not_saved(self):
        with fake_result("unavailable", "Docker не запущен."):
            data = self.client.post(self.url, {"code": "    return a + b"}).json()

        self.assertFalse(Submission.objects.exists())
        self.assertEqual(data["attempts"], 0)

    def test_empty_code_is_not_saved(self):
        self.client.post(self.url, {"code": "   "})
        self.assertFalse(Submission.objects.exists())


class StudentProgressPagesTests(TestCase):
    def setUp(self):
        self.section = Section.objects.create(name="Основы", slug="basics")
        self.solved_task = Task.objects.create(section=self.section, title="Первая", description="")
        self.open_task = Task.objects.create(section=self.section, title="Вторая", description="")
        self.student = User.objects.create_user("student", password="pass12345")
        self.other = User.objects.create_user("other", password="pass12345")
        Submission.objects.create(user=self.student, task=self.solved_task, code="x", status="fail")
        Submission.objects.create(user=self.student, task=self.solved_task, code="y", status="ok")
        Submission.objects.create(user=self.other, task=self.open_task, code="чужой код", status="ok")
        self.client.force_login(self.student)

    def test_home_shows_solved_count_per_section(self):
        response = self.client.get(reverse("home"))
        self.assertContains(response, "1 / 2")

    def test_section_marks_solved_tasks(self):
        response = self.client.get(reverse("section", args=["basics"]))
        tasks = {task.title: task for task in response.context["tasks"]}
        self.assertTrue(tasks["Первая"].is_solved)
        self.assertEqual(tasks["Первая"].attempt_count, 2)
        self.assertFalse(tasks["Вторая"].is_solved)
        self.assertEqual(response.context["solved_count"], 1)
        self.assertContains(response, "Решено 1 / 2")

    def test_history_shows_only_own_attempts(self):
        response = self.client.get(reverse("history"))
        self.assertEqual(response.context["total"], 2)
        self.assertNotContains(response, "чужой код")

    def test_history_filters_by_task(self):
        response = self.client.get(reverse("history"), {"task": self.open_task.id})
        self.assertEqual(response.context["total"], 0)
        self.assertContains(response, "Попыток пока нет.")

    def test_history_requires_login(self):
        self.client.logout()
        response = self.client.get(reverse("history"))
        self.assertEqual(response.status_code, 302)


class TeacherStatsTests(TestCase):
    def setUp(self):
        self.section = Section.objects.create(name="Основы", slug="basics")
        self.task = Task.objects.create(section=self.section, title="Сумма", description="")
        self.untouched = Task.objects.create(section=self.section, title="Пустая", description="")
        self.staff = User.objects.create_user("teacher", password="pass12345", is_staff=True)
        self.alice = User.objects.create_user("alice", password="pass12345")
        self.bob = User.objects.create_user("bob", password="pass12345")
        for status in ("fail", "fail", "ok", "ok"):
            Submission.objects.create(user=self.alice, task=self.task, code="a", status=status)
        Submission.objects.create(user=self.bob, task=self.task, code="b", status="error")
        self.client.force_login(self.staff)

    def test_stats_counts_per_task(self):
        response = self.client.get(reverse("stats"))
        tasks = {task.title: task for task in response.context["tasks"]}
        self.assertEqual(tasks["Сумма"].attempts, 5)
        self.assertEqual(tasks["Сумма"].tried, 2)
        self.assertEqual(tasks["Сумма"].solved, 1)
        self.assertEqual(tasks["Сумма"].success_rate, 50)
        self.assertIsNone(tasks["Пустая"].success_rate)

    def test_stats_counts_per_student(self):
        response = self.client.get(reverse("stats"))
        students = {student.username: student for student in response.context["students"]}
        self.assertNotIn("teacher", students)
        self.assertEqual(students["alice"].solved, 1)
        self.assertEqual(students["alice"].attempts, 4)
        self.assertEqual(students["bob"].solved, 0)
        self.assertEqual(students["bob"].attempts, 1)

    def test_task_stats_lists_students(self):
        response = self.client.get(reverse("stats_task", args=[self.task.id]))
        students = {student.username: student for student in response.context["students"]}
        self.assertEqual(students["alice"].attempts, 4)
        self.assertEqual(students["alice"].solved, 2)
        self.assertEqual(students["bob"].solved, 0)
        self.assertEqual(response.context["total"], 5)

    def test_user_stats_lists_attempts(self):
        response = self.client.get(reverse("stats_user", args=[self.alice.id]))
        self.assertEqual(response.context["total"], 4)
        self.assertEqual(response.context["solved_ids"], {self.task.id})

    def test_student_cannot_open_stats(self):
        self.client.force_login(self.alice)
        for url in (
            reverse("stats"),
            reverse("stats_task", args=[self.task.id]),
            reverse("stats_user", args=[self.bob.id]),
        ):
            self.assertEqual(self.client.get(url).status_code, 302, url)
