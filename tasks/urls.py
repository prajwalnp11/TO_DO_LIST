from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name="list"),
    path('complete/<int:pk>/', views.complete_task, name="complete_task"),
]