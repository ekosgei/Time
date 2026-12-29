from rest_framework.decorators import APIView
from rest_framework.response import Response
from rest_framework import status

from django.contrib.auth.models import User

from time_tracker.serializers import TimeActivitySerializer

from .models import TimeActivity, TimeSession

class ActivityListView(APIView):
    def get(self, request, username):
        user = User.objects.get(username=username)
        activities = TimeActivity.objects.filter(user=user)
        serializer = TimeActivitySerializer(activities, many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)
    
    def post(self, request, username):
        user = User.objects.get(username=username)
        serializer = TimeActivitySerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(user=user)
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    



class ActivityView(APIView):
    def get(self, request, username, activity_id):
        user = User.objects.get(username=username)
        activity = TimeActivity.objects.get(user=user, id=activity_id)
        serializer = TimeActivitySerializer(activity)
        return Response(serializer.data, status=status.HTTP_200_OK)

