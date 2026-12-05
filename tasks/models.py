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
    section = models.ForeignKey(Section, on_delete=models.CASCADE, related_name="tasks")
    title = models.CharField("Название", max_length=200)
    description = models.TextField("Описание")
    starter_code = models.TextField("Заготовка кода")
    test_code = models.TextField("Тесты (unittest)")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["id"]

    def __str__(self):
        return self.title
