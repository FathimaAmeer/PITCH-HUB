# users/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),         # homepage
    path('register/', views.register, name='register'),
    path('profile/', views.profile, name='profile'),
]
