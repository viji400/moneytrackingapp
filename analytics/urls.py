from django.urls import path
from . import views

urlpatterns = [
    path('charts/', views.analytics_view, name='analytics'), 

]