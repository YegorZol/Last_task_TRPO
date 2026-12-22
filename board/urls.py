from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('services/', views.services, name='services'),
    path('contacts/', views.contacts, name='contacts'),
    path('apply/', views.apply, name='apply'),
    path('applications/', views.applications, name='applications'),
    path('applications/<int:pk>/', views.update_application, name='update_application'),
    path('team/', views.team, name='team'),
    path('api/applications/', views.create_application, name='create_application'),
]

# Добавлен новый маршрут