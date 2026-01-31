from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),   
    path('decision_create/', views.decision_create, name='decision_create'), 
    path('decision_list/', views.decision_list, name='decision_list'),
    path('decision/delete/<int:pk>/', views.delete_decision, name='delete_decision'),
    path('decision/<int:pk>/update/', views.decision_update, name='decision_update'),
    path('decision/<int:pk>/', views.decision_read, name='decision_read'),
    path('decision/clear-all/', views.decision_clear_all, name='decision_clear_all'),
]