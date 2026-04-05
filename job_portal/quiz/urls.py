from django.urls import path
from . import views

urlpatterns = [
    path('', views.start_quiz, name='quiz_home'),
    path('start/', views.start_quiz, name='quiz_start'),
    path('play/', views.play_quiz, name='quiz_play'),
    path('result/', views.result_quiz, name='quiz_result'),
]
