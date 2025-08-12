from django.urls import path
from . import views

urlpatterns = [
    path('add/', views.add_transactions, name='add_transactions'),
    path('dashboard/', views.dashboard, name='dashboard'),
]
