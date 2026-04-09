from django.urls import path
from . import views

urlpatterns = [
    path('', views.notification_list, name='notifications'),
    path('read/<int:id>/', views.mark_as_read, name='mark_as_read'),
    path('interviews/', views.interviews, name='interviews'),
]
