
from django.urls import path
from . import views
urlpatterns = [
    path('c/', views.Teachers),
    path('d/', views.peoples),
  
]
