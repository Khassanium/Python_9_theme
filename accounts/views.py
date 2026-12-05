from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.views import LoginView
from django.shortcuts import redirect, render

from .forms import RegisterForm


class Login(LoginView):
    template_name = "auth.html"
    redirect_authenticated_user = True

    def get_context_data(self, **kwargs):
        kwargs.setdefault("register_form", RegisterForm())
        return super().get_context_data(**kwargs)


@login_required
def home(request):
    return render(request, "home.html")


def register(request):
    if request.user.is_authenticated:
        return redirect("home")
    if request.method != "POST":
        # форма регистрации живёт на странице /login/ (вкладка «Регистрация»)
        return redirect("login")

    form = RegisterForm(request.POST)
    if not form.is_valid():
        return render(
            request,
            "auth.html",
            {"form": AuthenticationForm(), "register_form": form},
        )

    login(request, form.save())
    return redirect("home")
