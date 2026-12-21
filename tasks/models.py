from django.core.validators import MaxValueValidator, MinValueValidator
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
    STARTER_SEPARATOR = "# ---"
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
        help_text=(
            "Неизменяемые части задания. Вместо каждого {code} подставится "
            "отдельное поле для кода студента."
        ),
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
        help_text=(
            "Функция по умолчанию для тест-кейсов. Например: solve. "
            "У кейса можно указать свою функцию."
        ),
    )
    test_code = models.TextField("Тесты (unittest)", blank=True)
    memory_limit = models.PositiveSmallIntegerField(
        "Лимит памяти, МБ",
        default=128,
        validators=[MinValueValidator(32), MaxValueValidator(1024)],
        help_text="Сколько памяти разрешено программе студента. От 32 до 1024 МБ.",
    )
    time_limit = models.PositiveSmallIntegerField(
        "Лимит времени, сек",
        default=5,
        validators=[MinValueValidator(1), MaxValueValidator(60)],
        help_text="Сколько секунд даётся на выполнение проверки. От 1 до 60.",
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["id"]

    def __str__(self):
        return self.title

    @property
    def slot_count(self):
        """Сколько мест {code} (полей для кода студента) в шаблоне."""
        return self.code_template.count("{code}")

    @staticmethod
    def split_starter_code(text):
        """Делит начальный код на части по строке-разделителю # ---."""
        lines = text.splitlines()
        if not any(line.strip() == Task.STARTER_SEPARATOR for line in lines):
            return [text]

        parts = [[]]
        for line in lines:
            if line.strip() == Task.STARTER_SEPARATOR:
                parts.append([])
            else:
                parts[-1].append(line)
        return ["\n".join(part) for part in parts]

    def starter_parts(self):
        """Начальный код для каждого поля студента."""
        parts = self.split_starter_code(self.starter_code)
        if len(parts) == 1:
            parts += [""] * max(self.slot_count - 1, 0)
        return parts

    def editor_blocks(self):
        """Блоки редактора по порядку: неизменяемый текст и поля студента."""
        fixed_parts = self.code_template.split("{code}")
        starters = self.starter_parts()
        blocks = []
        for index, fixed in enumerate(fixed_parts):
            if fixed:
                blocks.append({"type": "fixed", "text": fixed})
            if index < len(fixed_parts) - 1:
                blocks.append(
                    {
                        "type": "slot",
                        "number": index + 1,
                        "text": starters[index] if index < len(starters) else "",
                    }
                )
        return blocks

    def build_code(self, student_parts):
        """Подставляет фрагменты студента вместо {code} по порядку."""
        if isinstance(student_parts, str):
            student_parts = [student_parts]

        fixed_parts = self.code_template.split("{code}")
        if len(student_parts) != len(fixed_parts) - 1:
            raise ValueError("Количество фрагментов кода не совпадает с шаблоном.")

        code = fixed_parts[0]
        for index, student_code in enumerate(student_parts):
            code += student_code + fixed_parts[index + 1]
        return code


class TaskCase(models.Model):
    task = models.ForeignKey(Task, on_delete=models.CASCADE, related_name="cases")
    function_name = models.CharField(
        "Функция",
        max_length=100,
        blank=True,
        help_text="Имя проверяемой функции. Если не указать, используется функция из задачи.",
    )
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


class Submission(models.Model):
    """Одна отправка решения студентом на проверку."""

    STATUS_OK = "ok"
    STATUS_FAIL = "fail"
    STATUS_ERROR = "error"
    STATUS_CHOICES = [
        (STATUS_OK, "Решено"),
        (STATUS_FAIL, "Не пройдено"),
        (STATUS_ERROR, "Ошибка"),
    ]

    user = models.ForeignKey(
        "auth.User", on_delete=models.CASCADE, related_name="submissions"
    )
    task = models.ForeignKey(Task, on_delete=models.CASCADE, related_name="submissions")
    code = models.TextField(
        "Код",
        help_text="Фрагменты кода студента, разделённые строкой # ---.",
    )
    status = models.CharField("Результат", max_length=20, choices=STATUS_CHOICES)
    details = models.TextField("Вывод проверки", blank=True)
    created_at = models.DateTimeField("Отправлено", auto_now_add=True)

    class Meta:
        ordering = ["-created_at", "-id"]
        indexes = [models.Index(fields=["user", "task", "status"])]
        verbose_name = "попытка"
        verbose_name_plural = "попытки"

    def __str__(self):
        return f"{self.user} · {self.task} · {self.get_status_display()}"

    @staticmethod
    def join_parts(parts):
        """Склеивает фрагменты кода студента в одну строку для хранения."""
        return f"\n{Task.STARTER_SEPARATOR}\n".join(parts)
