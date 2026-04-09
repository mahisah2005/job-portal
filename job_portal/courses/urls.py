from django.urls import path
from . import views

urlpatterns = [
    path('', views.course_list, name='course_list'),
    path('<int:pk>/', views.course_detail, name='course_detail'),
    path('<int:pk>/purchase/', views.purchase_course, name='purchase_course'),
    path('<int:pk>/learning/', views.course_learning, name='course_learning'),
]
