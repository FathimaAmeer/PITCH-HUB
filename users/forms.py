from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Profile


# ------------------ Registration ------------------
class UserRegisterForm(UserCreationForm):
    """Registration form with email."""
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']


# ------------------ Update User ------------------
class UserUpdateForm(forms.ModelForm):
    """Update username + email."""
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ['username', 'email']


# ------------------ Update Profile ------------------
class ProfileUpdateForm(forms.ModelForm):
    """Update bio + profile picture."""
    class Meta:
        model = Profile
        fields = ['bio', 'profile_image']
