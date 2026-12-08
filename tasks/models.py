from django.db import models


class Section(models.Model):
    name = models.CharField("Название", max_length=200)
    slug = models.SlugField("Слаг", unique=True)
    order = models.PositiveSmallIntegerField("Порядок", default=0)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return self.name


class Task(models.Model):
    MODE_CASES = "cases"
    MODE_UNITTEST = "unittest"
    TEST_MODE_CHOICES = [
        (MODE_CASES, "Кейсы (аргументы → результат)"),
        (MODE_UNITTEST, "unittest (для сложных случаев)"),
    ]

    section = models.ForeignKey(Section, on_delete=models.CASCADE, related_name="tasks")
    title = models.CharField("Название", max_length=200)
    description = models.TextField("Описание")
    code_template = models.TextField(
        "Шаблон кода",
        default="{code}",
        help_text="Неизменяемая часть задания. Вместо {code} подставится код студента.",
    )
    starter_code = models.TextField("Начальный код студента", blank=True)
    test_mode = models.CharField(
        "Режим проверки",
        max_length=20,
        choices=TEST_MODE_CHOICES,
        default=MODE_CASES,
    )
    function_name = models.CharField(
        "Имя функции",
        max_length=100,
        default="solve",
        help_text="Имя функции из шаблона, которую вызывают тест-кейсы. Например: solve.",
    )
    test_code = models.TextField("Тесты (unittest)", blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["id"]

    def __str__(self):
        return self.title

    @property
    def template_prefix(self):
        """Часть шаблона до места {code} — показывается студенту как есть."""
        return self.code_template.partition("{code}")[0]

    @property
    def template_suffix(self):
        """Часть шаблона после места {code}."""
        return self.code_template.partition("{code}")[2]

    def build_code(self, student_code):
        """Собирает итоговый код: шаблон + код студента вместо {code}."""
        return self.code_template.replace("{code}", student_code)


class TaskCase(models.Model):
    task = models.ForeignKey(Task, on_delete=models.CASCADE, related_name="cases")
    input_data = models.TextField(
        "Входные данные",
        blank=True,
        help_text="Аргументы функции через запятую. Например: 10, 2",
    )
    expected_output = models.TextField("Ожидаемый результат", blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["id"]

    def __str__(self):
        return f"{self.task.title}: {self.input_data[:50]}"
