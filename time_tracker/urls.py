# Determines which endpoint receives the request.

from django.urls import path
from .views import ActivityView
from .views import ActivityListView

urlpatterns = [
    path('user/<str:username>/activities/', ActivityListView.as_view(), name='activities'),
    path('user/<str:username>/activities/<int:activity_id>/', ActivityView.as_view(), name='activity'),
    path('user/<str:username>/activities/', ActivityListView.as_view(), name='activities')
]