from django.urls import path
from . import views

urlpatterns = [
    path('', views.analyze_resume, name='resume_analyzer'),
    path('create/', views.create_resume, name='resume_create'),
    path('preview/', views.preview_resume, name='resume_preview'),
]
