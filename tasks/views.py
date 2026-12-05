from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, render
from django.views.decorators.http import require_POST

from .judge import run_tests
from .models import Section, Task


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
    code = request.POST.get("code", "")
    if not code.strip():
        return JsonResponse({"status": "error", "details": "Введите код."})
    return JsonResponse(run_tests(code, task.test_code))
