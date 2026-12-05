from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password


class RegisterForm(forms.Form):
    username = forms.CharField(
        label="Логин",
        max_length=150,
        validators=[User.username_validator],
    )
    password = forms.CharField(
        label="Пароль",
        widget=forms.PasswordInput,
        validators=[validate_password],
        help_text="Минимум 8 символов.",
    )

    def clean_username(self):
        username = self.cleaned_data["username"]
        if User.objects.filter(username__iexact=username).exists():
            raise forms.ValidationError("Этот логин уже занят.")
        return username

    def save(self):
        # create_user хэширует пароль исходным алгоритмом Django (PBKDF2)
        return User.objects.create_user(
            username=self.cleaned_data["username"],
            password=self.cleaned_data["password"],
        )
