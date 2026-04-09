from django.urls import path
from . import views

urlpatterns = [
    path('', views.job_list, name='jobs-list'),
    path('apply/<int:job_id>/', views.apply_job, name='apply-job'),
    path('save/<int:job_id>/', views.save_job, name='save-job'),
    path('api/recommendations/', views.get_recommendations_api, name='job-recommendations-api'),
    path('gap/<int:job_id>/', views.skill_gap_analysis, name='skill-gap'),
]
