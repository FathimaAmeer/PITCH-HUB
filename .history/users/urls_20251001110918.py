from django.urls import path
from . import views

app_name = "users"

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('profile/', views.profile, name='profile'),
    path('edit/', views.edit_profile, name='edit_profile'),        # ✅ new
    path('password/', views.change_password, name='change_password'),  # ✅ new
    path('delete/', views.delete_account, name='delete_account'),      # ✅ new
]
