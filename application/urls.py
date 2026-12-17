from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('applications/', views.job_list, name='list'),
    path('applications/add/', views.job_add, name='add'),
    path('applications/<int:pk>/edit/', views.job_edit, name='edit'),
    path('applications/<int:pk>/delete/', views.job_delete, name='delete'),
]
