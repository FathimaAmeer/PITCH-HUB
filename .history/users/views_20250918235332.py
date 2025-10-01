from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import UserForm, ProfileForm

@login_required
def profile_view(request):
    profile = getattr(request.user, 'profile', None)
    return render(request, 'users/profile.html', {'profile': profile})

@login_required
def edit_profile(request):
    user = request.user
    profile = getattr(user, 'profile', None)
    if profile is None:
        from .models import Profile
        profile = Profile.objects.create(user=user)

    if request.method == 'POST':
        user_form = UserForm(request.POST, instance=user)
        profile_form = ProfileForm(request.POST, request.FILES, instance=profile)
        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            messages.success(request, 'Profile updated successfully.')
            return redirect('users:profile')
        else:
            messages.error(request, 'Please fix the errors below.')
    else:
        user_form = UserForm(instance=user)
        profile_form = ProfileForm(instance=profile)

    return render(request, 'users/edit_profile.html', {
        'user_form': user_form,
        'profile_form': profile_form,
        'profile': profile,
    })
