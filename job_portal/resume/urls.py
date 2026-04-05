from django.urls import path
from . import views

urlpatterns = [
    path('', views.create_resume, name='resume_home'), 
    path('create/', views.create_resume, name='resume_create'),
    path('preview/', views.preview_resume, name='resume_preview'),
]
