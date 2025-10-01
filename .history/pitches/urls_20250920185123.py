#pitches/url.py 
from django.urls import path
from . import views   # <-- this points to pitches/views.py

urlpatterns = [
    path('', views.home, name='home'),   # Home page
    path('pitches/', views.pitch_list, name='pitch_list'),
    path('create/', views.create_pitch, name='create_pitch'),
    path('pitches/<int:pk>/', views.pitch_detail, name='pitch_detail'),
    path('pitches/<int:pk>/like/', views.toggle_like, name='toggle_like'),
    path('leaderboard/', views.leaderboard, name='leaderboard'),
]
