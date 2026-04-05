from django.urls import path
from . import views

urlpatterns = [
    path('', views.job_list, name='jobs-list'),
    path('apply/<int:id>/', views.apply_job, name='apply_job'),
]
