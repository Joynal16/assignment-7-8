from django.urls import path
from . import views

urlpatterns = [
    path('e/', views.Hello),
    path('f/', views.Hi),
]
