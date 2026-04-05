from django.urls import path
from . import views

urlpatterns = [
    path('', views.company_list, name='company_list'),
    path('<int:id>/', views.company_detail, name='company_detail'),
    path('<int:id>/prefer/', views.toggle_prefer, name='toggle_prefer'),
]
