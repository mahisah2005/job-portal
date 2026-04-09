from django.urls import path
from . import views

urlpatterns = [
    path('', views.roadmap_list, name='roadmap_list'),
    path('select/', views.select_career_goal, name='select_career_goal'),
    path('generate/<str:goal_key>/', views.generate_roadmap, name='generate_roadmap'),
    path('<int:pk>/', views.roadmap_detail, name='roadmap_detail'),
    path('<int:pk>/complete-step/<int:step_id>/', views.complete_step, name='complete_step'),
    path('<int:pk>/delete/', views.delete_roadmap, name='delete_roadmap'),
]
