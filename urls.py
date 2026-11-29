from django.urls import path
from .time_tracker import views

urlpatterns = [
    path('api/hello/', views.hello_world),
]