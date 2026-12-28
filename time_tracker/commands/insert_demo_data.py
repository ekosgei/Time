from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from time_tracker.models import TimeActivity, TimeSession
from django.utils import timezone
from datetime import timedelta
from serializers import TimeActivitySerializer, TimeSessionSerializer
import json

class Command(BaseCommand):

    # load the activities
    with open("demo_data.json", "r") as file:
        data = json.load(file)
        activity_serializer = TimeActivitySerializer(data=data, many=True)
        activity_serializer.save()
    
    with open("demo_data")

