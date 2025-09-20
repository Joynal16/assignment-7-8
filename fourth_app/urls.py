
from django.urls import path
from . import views

urlpatterns = [
    path('i/', views.Boy),
    path('j/', views.Girl),
]