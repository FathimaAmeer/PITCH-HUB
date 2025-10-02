# users/views.py
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth import update_session_auth_hash
from .forms import UserRegisterForm, UserUpdateForm, ProfileUpdateForm
from .models import Profile


def home(request):
    """Site homepage."""
    return render(request, 'users/home.html')


def register(request):
    """User registration view (uses a ModelForm in users/forms.py)."""
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, '✅ Account created! You can now log in.')
            return redirect('login')  # django.contrib.auth login view
    else:
        form = UserRegisterForm()

    return render(request, 'users/register.html', {'form': form})


@login_required
def profile(request):
    """Profile page with stats."""
    profile = Profile.objects.get(user=request.user)
    return render(request, 'users/profile.html', {'profile': profile})


@login_required
def edit_profile(request):
    """Allow user to update profile info + picture."""
    profile = Profile.objects.get(user=request.user)

    if request.method == 'POST':
        u_form = UserUpdateForm(request.POST, instance=request.user)
        p_form = ProfileUpdateForm(request.POST, request.FILES, instance=profile)
        if u_form.is_valid() and p_form.is_valid():
            u_form.save()
            p_form.save()
            messages.success(request, "✅ Your profile was updated successfully!")
            return redirect('users:profile')
    else:
        u_form = UserUpdateForm(instance=request.user)
        p_form = ProfileUpdateForm(instance=profile)

    context = {'u_form': u_form, 'p_form': p_form}
    return render(request, 'users/edit_profile.html', context)


@login_required
def change_password(request):
    """Allow user to change password."""
    if request.method == 'POST':
        form = PasswordChangeForm(request.user, request.POST)
        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)  # keep user logged in
            messages.success(request, "🔑 Your password was updated successfully!")
            return redirect('users:profile')
    else:
        form = PasswordChangeForm(request.user)

    return render(request, 'users/change_password.html', {'form': form})


@login_required
def delete_account(request):
    """Allow user to delete their account with confirmation."""
    if request.method == "POST":
        user = request.user
        user.delete()
        messages.success(request, "🗑️ Your account has been deleted successfully.")
        return redirect('home')  # homepage after deletion
    return render(request, 'users/delete_account.html')

@login_required
def profile(request):
    """Profile page with stats + user's pitches."""
    profile = Profile.objects.get(user=request.user)
    user_pitches = request.user.pitches.all().order_by("-created_at")  # ✅ all pitches uploaded by user
    return render(request, 'users/profile.html', {
        'profile': profile,
        'user_pitches': user_pitches
    })