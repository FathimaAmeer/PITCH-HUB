# users/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),                # homepage inside users
    path('register/', views.register, name='register'),  # register route
    path('profile/', views.profile, name='profile'),     # profile page
]
