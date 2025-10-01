# users/views.py
from django.shortcuts import render, redirect
from .forms import UserRegisterForm
from django.contrib import messages
from django.contrib.auth.decorators import login_required

def home(request):
    """Site homepage."""
    return render(request, 'users/home.html')

def register(request):
    """User registration view (uses a ModelForm in users/forms.py)."""
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Account created! You can now log in.')
            return redirect('login')  # django.contrib.auth login view
    else:
        form = UserRegisterForm()

    return render(request, 'users/register.html', {'form': form})

@login_required
def profile(request):
    """Simple profile page (requires login)."""
    return render(request, 'users/profile.html')
