from django.contrib import admin

from .models import Section, Submission, Task, TaskCase


class TaskCaseInline(admin.TabularInline):
    model = TaskCase
    extra = 1


@admin.register(Section)
class SectionAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "order")


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ("title", "section", "test_mode", "created_at")
    list_filter = ("section", "test_mode")
    search_fields = ("title",)
    inlines = [TaskCaseInline]


@admin.register(Submission)
class SubmissionAdmin(admin.ModelAdmin):
    list_display = ("user", "task", "status", "created_at")
    list_filter = ("status", "task__section")
    search_fields = ("user__username", "task__title")
    raw_id_fields = ("user", "task")
