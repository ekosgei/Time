#Validates incoming data and converts data into JSON-compatible representations.
from django.db.migrations import serializer
from rest_framework import serializers
from django.utils import timezone

from .models import TimeActivity, TimeSession

class TimeActivitySerializer(serializers.ModelSerializer):
    class Meta:
        model = TimeActivity
        fields = ['user','id','dayone', 'activity_name']
        read_only_fields = ['user', 'id']  # Exclude the user field from the serializer

    def validate_dayone(self, value):
        if value > timezone.now():
            raise serializer.ValidationError("The dayone field cannot be in the future.")

        return value

class TimeSessionSerializer(serializers.ModelSerializer):
    class Meta:
        model = TimeSession
        fields = ['id', 'session_date', 'start_time', 'end_time', 'activity']
        read_only_fields = ['id', 'activity']  # Exclude the id and activity fields from the serializer

        