from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse


class AuthTests(TestCase):
    def test_register_logs_in_and_opens_home(self):
        response = self.client.post(
            reverse("register"),
            {"username": "ivan", "password": "Str0ngPass!"},
            follow=True,
        )
        self.assertRedirects(response, reverse("home"))
        self.assertEqual(response.context["user"].username, "ivan")

    def test_short_password_is_rejected(self):
        response = self.client.post(reverse("register"), {"username": "ivan", "password": "123"})
        self.assertEqual(response.status_code, 200)
        self.assertFalse(User.objects.exists())

    def test_home_requires_login(self):
        response = self.client.get(reverse("home"))
        self.assertRedirects(response, f"{reverse('login')}?next={reverse('home')}")
