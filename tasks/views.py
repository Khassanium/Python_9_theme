from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.db.models import Count, Max, Q
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import TaskCaseForm, TaskForm
from .judge import run_tests
from .models import Section, Submission, Task, TaskCase


# статусы проверки, которые считаются попыткой студента
# («unavailable» — сбой проверки, а не ошибка в решении, его не записываем)
RECORDED_STATUSES = {Submission.STATUS_OK, Submission.STATUS_FAIL, Submission.STATUS_ERROR}

SOLVED = Q(submissions__status=Submission.STATUS_OK)


def _solved_task_ids(user, **filters):
    return set(
        Submission.objects.filter(
            user=user, status=Submission.STATUS_OK, **filters
        ).values_list("task_id", flat=True)
    )


@login_required
def home(request):
    sections = Section.objects.annotate(task_count=Count("tasks"))
    solved = dict(
        Submission.objects.filter(user=request.user, status=Submission.STATUS_OK)
        .values_list("task__section")
        .annotate(count=Count("task", distinct=True))
    )
    for item in sections:
        item.solved_count = solved.get(item.id, 0)
    return render(request, "home.html", {"sections": sections})


@login_required
def section(request, slug):
    section = get_object_or_404(Section, slug=slug)
    tasks = list(section.tasks.all())
    solved = _solved_task_ids(request.user, task__section=section)
    attempts = dict(
        Submission.objects.filter(user=request.user, task__section=section)
        .values_list("task")
        .annotate(count=Count("id"))
    )
    for task in tasks:
        task.is_solved = task.id in solved
        task.attempt_count = attempts.get(task.id, 0)
    return render(
        request,
        "section.html",
        {
            "section": section,
            "tasks": tasks,
            "solved_count": len(solved),
        },
    )


@login_required
@require_POST
def check(request, task_id):
    task = get_object_or_404(Task, pk=task_id)
    codes = request.POST.getlist("code")
    if not any(code.strip() for code in codes):
        return JsonResponse({"status": "error", "details": "Введите код."})

    result = run_tests(codes, task)
    if result.get("status") in RECORDED_STATUSES:
        Submission.objects.create(
            user=request.user,
            task=task,
            code=Submission.join_parts(codes),
            status=result["status"],
            details=result.get("details", ""),
        )
    user_attempts = task.submissions.filter(user=request.user)
    result["attempts"] = user_attempts.count()
    result["solved"] = user_attempts.filter(status=Submission.STATUS_OK).exists()
    return JsonResponse(result)


@login_required
def history(request):
    """Попытки текущего пользователя, можно отфильтровать по задаче."""
    submissions = Submission.objects.filter(user=request.user).select_related(
        "task", "task__section"
    )
    task = None
    task_id = request.GET.get("task")
    if task_id and task_id.isdigit():
        task = get_object_or_404(Task, pk=task_id)
        submissions = submissions.filter(task=task)
    return render(
        request,
        "history.html",
        {
            "task": task,
            "submissions": submissions[:200],
            "total": submissions.count(),
            "solved_ids": _solved_task_ids(request.user),
        },
    )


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


@staff_member_required(login_url="login")
def stats(request):
    tasks = (
        Task.objects.select_related("section")
        .order_by("section__order", "section__id", "id")
        .annotate(
            attempts=Count("submissions"),
            tried=Count("submissions__user", distinct=True),
            solved=Count("submissions__user", filter=SOLVED, distinct=True),
        )
    )
    for task in tasks:
        task.success_rate = round(100 * task.solved / task.tried) if task.tried else None

    students = (
        User.objects.filter(is_staff=False)
        .annotate(
            attempts=Count("submissions"),
            solved=Count("submissions__task", filter=SOLVED, distinct=True),
            last_attempt=Max("submissions__created_at"),
        )
        .order_by("-solved", "attempts", "username")
    )
    return render(
        request,
        "stats.html",
        {
            "tasks": tasks,
            "students": students,
            "task_total": Task.objects.count(),
            "attempt_total": Submission.objects.count(),
        },
    )


@staff_member_required(login_url="login")
def stats_task(request, task_id):
    task = get_object_or_404(Task.objects.select_related("section"), pk=task_id)
    students = (
        User.objects.filter(submissions__task=task)
        .annotate(
            attempts=Count("submissions", filter=Q(submissions__task=task)),
            solved=Count(
                "submissions",
                filter=Q(submissions__task=task) & SOLVED,
            ),
            last_attempt=Max(
                "submissions__created_at", filter=Q(submissions__task=task)
            ),
        )
        .order_by("-solved", "attempts", "username")
    )
    submissions = task.submissions.select_related("user", "task", "task__section")
    return render(
        request,
        "stats_task.html",
        {
            "task": task,
            "students": students,
            "submissions": submissions[:100],
            "total": submissions.count(),
        },
    )


@staff_member_required(login_url="login")
def stats_user(request, user_id):
    student = get_object_or_404(User, pk=user_id)
    submissions = student.submissions.select_related("task", "task__section")
    return render(
        request,
        "stats_user.html",
        {
            "student": student,
            "submissions": submissions[:200],
            "total": submissions.count(),
            "solved_ids": _solved_task_ids(student),
        },
    )
