from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from time_tracker.models import TimeActivity, TimeSession
from time_tracker.serializers import TimeActivitySerializer, TimeSessionSerializer
from django.utils import timezone

from datetime import datetime as dt
import json
import questionary
import argparse
import os

# run python manage.py insert_demo_data --help to print the help messages
# NOTE: please run 'python manage.py insert_demo_data -- [arguments]'. The -- is very important. Leaving it out becomes a matter of national security. 

class Command(BaseCommand):

    help = """

Format: call this with: 'python manage.py insert_demo_data -- [arguments]'
    
List of arguments:
    * '-l' means load all entries to the db from a json file. You must specify whether to load activities or sessions afterwards.
    * '-c' means create an entry from the terminal. You must specify whether to create activities or sessions afterwards.
    * '-a' represents an activity
    * '-s' represents a sessions

Examples:
    * '-l -a' means load the activities specified in demo_data_activity.json.
    * '-l -a -s' means load the activities then the sessions after (specified in demo_data_activity.json and demo_data_session.json).
    NOTE: running -a -s or -s -a will always load activities first to avoid foreign key conflicts. 
    * '-c -a' means create an activity in the terminal.
    * '-c -s' means create a session in the terminal. 

           """
    
    def add_arguments(self, parser):
        parser.add_argument("first", nargs="?", help="-l (load) or -c (create)")
        parser.add_argument("second", nargs="?", help="-a (activity) or -s (session)")
        parser.add_argument("third", nargs="?", help="-a (activity) or -s (session)")

        def create_parser(self, *args, **kwargs):
            parser = super().create_parser(*args, **kwargs)
            parser.formatter_class = argparse.RawTextHelpFormatter
            return parser

    def handle(self, *args, **options):
        first = options["first"]
        second = options["second"]
        third = options["third"]

        if first == "-l" and {second, third} == {"-a", "-s"}:
            self.load_activities()
            self.load_sessions()
            self.stdout.write("Activities and sessions loaded to db.")
        elif first == "-l" and second == "-a":
            self.load_activities()
            self.stdout.write("Activities loaded to db.")
        elif first == "-l" and second == "-s":
            self.load_sessions()
            self.stdout.write("Sessions loaded to db.")
        elif first == "-c" and second == "-a":
            self.create_activity()
        elif first == "-c" and second == "-s":
            self.create_session()
        elif first == "-d":
            self.delete_db()
        else:
            self.stdout.write("Invalid sequence of arguments.")

    def load_activities(self):
        with open("time_tracker/management/commands/demo_json/demo_data_activity.json", "r") as file:
            data = json.load(file)
            activity_serializer = TimeActivitySerializer(data=data, many=True)
            # ensure that the json entries are valid time activities 
            activity_serializer.is_valid(raise_exception=True)
            activity_serializer.save()
        
    def load_sessions(self):
        with open("time_tracker/management/commands/demo_json/demo_data_session.json", "r") as file:
            data = json.load(file)
            activity_serializer = TimeSessionSerializer(data=data, many=True)
            # ensure that the json entries are valid time activities 
            activity_serializer.is_valid(raise_exception=True)
            activity_serializer.save()

    def create_session(self):

        self.print_activity_id_options()

        form = questionary.form(
            session_date=questionary.text(
                "Enter a session date (YYYY-MM-DD) or leave blank to default to today's date."
            ),
            session_start_time=questionary.text(
                "Enter a start time (HH:MM) or leave blank to default to today's date."
            ),
            session_end_time=questionary.text(
                "Enter an end time (HH:MM) or leave blank to default to today's date."
            ),
            session_activity_foreign_key=questionary.text(
                "Enter the numeric value of the activity you want to link. See above for ideas."
            )
        ).ask()

        form["session_date"] = (
            dt.strptime(form["session_date"], "%Y-%m-%d")
            if form["session_date"]
            else dt.now()
        )
        form["session_start_time"] = (
            dt.strptime(form["session_start_time"], "%H:%M")
            if form["session_start_time"]
            else dt.now()
        )
        form["session_end_time"] = (
            dt.strptime(form["session_end_time"], "%H:%M")
            if form["session_end_time"]
            else dt.now()
        )

        session = TimeSession(
            session_date=timezone.make_aware(form["session_date"]),
            start_time=timezone.make_aware(form["session_start_time"]),
            end_time=timezone.make_aware(form["session_end_time"]),
            activity=TimeActivity.objects.get(pk=int(form["session_activity_foreign_key"]))
        )

        session.save()
        self.stdout.write("activity added")

    def create_activity(self):

        form = questionary.form(
            dayone=questionary.text(
                "Enter a date (YYYY-MM-DD) or leave blank to default to today's date."
            ),
            activity_name=questionary.text(
                "Enter the name for this activity"
            ),
            user=questionary.text(
                "Enter the name of the user associated with this activity. Options: 'ben' or 'evelyne' no caps (or other username)."
            )
        ).ask()

        form["dayone"] = (
            dt.strptime(form["dayone"], "%Y-%m-%d")
            if form["dayone"]
            else dt.now()
        )

        activity = TimeActivity(
            dayone=timezone.make_aware(form["dayone"]),
            activity_name=form["activity_name"],
            user=User.objects.get(username=form["user"])
        )

        activity.save()
        self.stdout.write("activity added")

    def print_activity_id_options(self):
        self.stdout.write("Here are some id options and their corresponding activity if you don't have one in mind.")
        for activity in TimeActivity.objects.all():
            self.stdout.write(f"{activity.pk} -> {activity.activity_name}")
    
    def delete_db(self):
        
        form = questionary.form(
            verdict=questionary.text(
                "This action will delete all activities and sessions in the db. Are you sure you want to continue. Enter 'y' or 'n'"
            )
        ).ask()

        if form["verdict"] == "y":
            TimeSession.objects.all().delete()
            self.stdout.write("Sessions deleted successfully")
            TimeActivity.objects.all().delete()
            self.stdout.write("Activities deleted successfully")




    

