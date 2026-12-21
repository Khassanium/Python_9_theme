from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("history/", views.history, name="history"),
    path("manage/", views.manage_tasks, name="manage_tasks"),
    path("manage/stats/", views.stats, name="stats"),
    path("manage/stats/tasks/<int:task_id>/", views.stats_task, name="stats_task"),
    path("manage/stats/users/<int:user_id>/", views.stats_user, name="stats_user"),
    path("manage/tasks/new/", views.task_create, name="task_create"),
    path("manage/tasks/<int:task_id>/edit/", views.task_edit, name="task_edit"),
    path("manage/tasks/<int:task_id>/delete/", views.task_delete, name="task_delete"),
    path("manage/tasks/<int:task_id>/cases/", views.task_cases, name="task_cases"),
    path("manage/cases/<int:case_id>/delete/", views.case_delete, name="case_delete"),
    path("sections/<slug:slug>/", views.section, name="section"),
    path("tasks/<int:task_id>/check/", views.check, name="check"),
]
