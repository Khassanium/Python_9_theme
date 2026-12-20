from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import TaskCaseForm, TaskForm
from .judge import run_tests
from .models import Section, Task, TaskCase


@login_required
def home(request):
    return render(request, "home.html", {"sections": Section.objects.all()})


@login_required
def section(request, slug):
    section = get_object_or_404(Section, slug=slug)
    return render(
        request,
        "section.html",
        {"section": section, "tasks": section.tasks.all()},
    )


@login_required
@require_POST
def check(request, task_id):
    task = get_object_or_404(Task, pk=task_id)
    codes = request.POST.getlist("code")
    if not any(code.strip() for code in codes):
        return JsonResponse({"status": "error", "details": "Введите код."})
    return JsonResponse(run_tests(codes, task))


@staff_member_required(login_url="login")
def manage_tasks(request):
    sections = Section.objects.prefetch_related("tasks", "tasks__cases")
    return render(request, "manage.html", {"sections": sections})


@staff_member_required(login_url="login")
def task_create(request):
    form = TaskForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        task = form.save()
        messages.success(request, "Задача создана.")
        if task.test_mode == Task.MODE_CASES:
            messages.info(request, "Добавьте тест-кейсы для этой задачи.")
            return redirect("task_cases", task_id=task.id)
        return redirect("manage_tasks")
    return render(request, "task_form.html", {"form": form, "page_title": "Новая задача"})


@staff_member_required(login_url="login")
def task_edit(request, task_id):
    task = get_object_or_404(Task, pk=task_id)
    form = TaskForm(request.POST or None, instance=task)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Задача сохранена.")
        return redirect("manage_tasks")
    return render(
        request,
        "task_form.html",
        {"form": form, "page_title": "Редактирование задачи"},
    )


@staff_member_required(login_url="login")
def task_delete(request, task_id):
    task = get_object_or_404(Task, pk=task_id)
    if request.method == "POST":
        task.delete()
        messages.success(request, "Задача удалена.")
        return redirect("manage_tasks")
    return render(request, "task_confirm_delete.html", {"task": task})


@staff_member_required(login_url="login")
def task_cases(request, task_id):
    task = get_object_or_404(Task, pk=task_id)
    form = TaskCaseForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        case = form.save(commit=False)
        case.task = task
        case.save()
        messages.success(request, "Тест-кейс добавлен.")
        return redirect("task_cases", task_id=task.id)
    return render(
        request,
        "task_cases.html",
        {"task": task, "form": form, "cases": task.cases.all()},
    )


@staff_member_required(login_url="login")
@require_POST
def case_delete(request, case_id):
    case = get_object_or_404(TaskCase, pk=case_id)
    task_id = case.task_id
    case.delete()
    messages.success(request, "Тест-кейс удалён.")
    return redirect("task_cases", task_id=task_id)
