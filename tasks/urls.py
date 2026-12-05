from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("sections/<slug:slug>/", views.section, name="section"),
    path("tasks/<int:task_id>/check/", views.check, name="check"),
]
