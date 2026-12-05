from django.contrib import admin

from .models import Section, Task


@admin.register(Section)
class SectionAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "order")


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ("title", "section", "created_at")
    list_filter = ("section",)
    search_fields = ("title",)
