from django.urls import path
from . import views

urlpatterns = [
    path('', views.course_recommendations, name='course_recommendations'),
    path('generate/', views.generate_recommendations, name='generate_recommendations'),
    path('<int:recommendation_id>/', views.course_detail, name='course_detail'),
    path('<int:recommendation_id>/progress/', views.track_course_progress, name='track_course_progress'),
    path('<int:recommendation_id>/feedback/', views.submit_feedback, name='submit_feedback'),
]
