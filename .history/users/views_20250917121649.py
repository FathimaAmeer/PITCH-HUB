# users/views.py
from django.shortcuts import render, redirect
from .forms import UserRegisterForm
from django.contrib import messages
from django.contrib.auth.decorators import login_required

# Register new users
def register(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, 'Account created! You can now log in.')
            return redirect('login')    # redirects to Django's built-in login view
    else:
        form = UserRegisterForm()
    return render(request, 'users/register.html', {'form': form})

# Show profile (only if logged in)
@login_required
def profile(request):
    return render(request, 'users/profile.html')
