# users/views.py
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout as auth_logout

# try to import custom form if you already made one; otherwise use fallback
try:
    from .forms import UserRegisterForm
except Exception:
    from django.contrib.auth.forms import UserCreationForm as UserRegisterForm


def home(request):
    """
    Homepage for site — small welcome and links.
    (This is also used in pitchhub/urls.py as root '/')
    """
    return render(request, "users/home.html")


def register(request):
    if request.method == "POST":
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Account created! You can now log in.")
            return redirect("login")
        else:
            messages.error(request, "Please fix the errors below.")
    else:
        form = UserRegisterForm()
    return render(request, "users/register.html", {"form": form})


@login_required
def profile(request):
    """
    Simple profile display. You can expand this to allow editing & image upload later.
    """
    return render(request, "users/profile.html")


def logout_view(request):
    """
    Logout that accepts GET or POST and redirects to login.
    Accepting GET is convenient for development; for production prefer POST-only.
    """
    auth_logout(request)
    messages.info(request, "You have been logged out.")
    return redirect("login")
