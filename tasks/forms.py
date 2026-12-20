import ast

from django import forms

from .models import Task, TaskCase


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = [
            "section",
            "title",
            "description",
            "code_template",
            "starter_code",
            "test_mode",
            "memory_limit",
            "time_limit",
            "test_code",
        ]
        widgets = {
            "description": forms.Textarea(attrs={"rows": 6}),
            "code_template": forms.Textarea(
                attrs={"rows": 10, "class": "code", "spellcheck": "false"}
            ),
            "starter_code": forms.Textarea(
                attrs={"rows": 10, "class": "code", "spellcheck": "false"}
            ),
            "test_code": forms.Textarea(
                attrs={"rows": 12, "class": "code", "spellcheck": "false"}
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # отступы тела функции — часть кода, их нельзя обрезать
        self.fields["starter_code"].strip = False

    def clean_code_template(self):
        template = self.cleaned_data["code_template"]
        if template.count("{code}") < 1:
            raise forms.ValidationError(
                "В шаблоне должно быть хотя бы одно место {code} для кода студента."
            )
        return template

    def clean_test_code(self):
        test_code = self.cleaned_data["test_code"].strip()
        if not test_code:
            return ""
        try:
            ast.parse(test_code)
        except SyntaxError as exc:
            raise forms.ValidationError(
                f"Синтаксическая ошибка в тестах, строка {exc.lineno}: {exc.msg}."
            )
        return test_code

    def clean(self):
        cleaned_data = super().clean()
        if (
            cleaned_data.get("test_mode") == Task.MODE_UNITTEST
            and not cleaned_data.get("test_code")
        ):
            self.add_error("test_code", "Для режима unittest нужны тесты.")

        template = cleaned_data.get("code_template")
        starter = cleaned_data.get("starter_code")
        if template and starter is not None:
            slots = template.count("{code}")
            parts = Task.split_starter_code(starter)
            # один разделитель уже даёт две части, значит разделитель использован
            if slots > 0 and len(parts) > 1 and len(parts) != slots:
                self.add_error(
                    "starter_code",
                    f"Частей начального кода ({len(parts)}) должно быть столько же, "
                    f"сколько мест {{code}} в шаблоне ({slots}). "
                    f"Разделяйте части строкой {Task.STARTER_SEPARATOR}.",
                )
        return cleaned_data


class TaskCaseForm(forms.ModelForm):
    class Meta:
        model = TaskCase
        fields = ["function_name", "input_data", "expected_output"]
        widgets = {
            "input_data": forms.Textarea(
                attrs={"rows": 3, "class": "code", "spellcheck": "false"}
            ),
            "expected_output": forms.Textarea(
                attrs={"rows": 3, "class": "code", "spellcheck": "false"}
            ),
        }

    def clean_function_name(self):
        name = self.cleaned_data["function_name"].strip()
        if name and not name.isidentifier():
            raise forms.ValidationError(
                "Имя функции должно быть допустимым именем Python, например solve."
            )
        return name

    def clean_input_data(self):
        text = self.cleaned_data["input_data"].strip()
        if not text:
            return ""
        try:
            compile(f"({text},)", "<case>", "eval")
        except SyntaxError:
            raise forms.ValidationError(
                "Неверный синтаксис. Аргументы перечисляются через запятую, например: 10, 2"
            )
        return text
