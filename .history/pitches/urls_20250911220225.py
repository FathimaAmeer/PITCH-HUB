# pitches/urls.py
from django.urls import path
from . import views

urlpatterns = [
    # Show all pitches
    path('', views.pitch_list, name='pitch_list'),

    # Create a new pitch
    path('create/', views.create_pitch, name='create_pitch'),

    # Leaderboard / Trending
    path('leaderboard/', views.leaderboard, name='leaderboard'),

    # Like / Unlike
    path('like/<int:pk>/', views.toggle_like, name='toggle_like'),

    # Pitch detail page (with comments) — keep this last so 'leaderboard/' doesn't match it
    path('<int:pk>/', views.pitch_detail, name='pitch_detail'),
]
