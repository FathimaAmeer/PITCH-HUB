from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),                     # Landing page (home.html)
    path('pitches/', views.pitch_list, name='pitch_list'), # All pitches
    path('create/', views.create_pitch, name='create_pitch'),
    path('pitches/<int:pk>/', views.pitch_detail, name='pitch_detail'),
    path('pitches/<int:pk>/like/', views.toggle_like, name='toggle_like'),
    path('leaderboard/', views.leaderboard, name='leaderboard'),
]
