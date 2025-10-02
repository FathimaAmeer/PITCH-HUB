from django.urls import path
from . import views

urlpatterns = [
    path('', views.pitch_list, name='pitch_list'),   # now /pitches/ shows list
    path('create/', views.create_pitch, name='create_pitch'),
    path('<int:pk>/', views.pitch_detail, name='pitch_detail'),
    path('<int:pk>/like/', views.toggle_like, name='toggle_like'),
    path('leaderboard/', views.leaderboard, name='leaderboard'),
    path('<int:pk>/delete/', views.delete_pitch, name='delete_pitch'),  
]
