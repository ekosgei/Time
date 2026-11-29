from django.db import models
from django.contrib.auth.models import User


class TimeActivity(models.Model):
    dayone = models.DateTimeField()
    activity_name = models.CharField(max_length =100)
    user = models.ForeignKey(
       User,
        on_delete=models.CASCADE,
        related_name='activities'
    )  

class TimeSession(models.Model):
    session_date = models.DateTimeField()
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()
    activity = models.ForeignKey(
        TimeActivity,
        on_delete=models.CASCADE,
        related_name='sessions'
    )

