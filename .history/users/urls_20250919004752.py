# users/urls.py
from django.urls import path
from . import views

app_name = "users"

urlpatterns = [
    # home at /  (we also map root in project urls; keeping this is OK)
    path('', views.home, name='home'),

    # register & profile
    path('register/', views.register, name='register'),
    path('profile/', views.profile, name='profile'),
]
