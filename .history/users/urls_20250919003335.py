from django.urls import path
from . import views

app_name = "users"

urlpatterns = [
    # Register & Profile only
    path('register/', views.register, name='register'),
    path('profile/', views.profile, name='profile'),
]
