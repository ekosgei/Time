#Validates incoming data and converts data into JSON-compatible representations.
from rest_framework import serializers
from .models import TimeActivity, TimeSession, UserName

class TimeActivitySerializer(serializers.ModelSerializer):
    class Meta:
        model = TimeActivity
        fields = '__all__'

class TimeSessionSerializer(serializers.ModelSerializer):
    class Meta:
        model = TimeSession
        fields = '__all__'

class UserNameSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserName
        fields = ['first_name', 'last_name', 'id']
        