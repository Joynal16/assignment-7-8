from django.urls import path
from . import views
urlpatterns = [
    path('a/', views.Classes),
    path('b/', views.students),
]