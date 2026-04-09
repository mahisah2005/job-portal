from django.urls import path
from . import views

urlpatterns = [
    path('', views.leaderboard_view, name='leaderboard'),
    path('user/<str:username>/', views.user_profile_ranking, name='user_ranking'),
    path('api/data/', views.leaderboard_api_data, name='leaderboard_api'),
]
