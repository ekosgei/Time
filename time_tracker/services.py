#Services handle business operations.

from models import TimeSession, TimeActivity
from rest_framework.exceptions import APIException


class SessionNotFound(APIException):

    status_code = 404
    default_detail = "Could not be found"

    def __init__(self, session_id, activity_id):
        detail = f"session with id: {session_id} could not be found under activity id: {activity_id}"
        super().__init__(detail)

class ActivityNotFound(APIException):

    status_code = 404
    default_detail = "Could not be found"

    def __init__(self, activity_id):
        detail = f"activity with id: {activity_id} could not be found"
        super().__init__(detail)

    
def get_sessions(user_id, activity_id) -> list[TimeSession]:
    return TimeSession.objects.filter(
        activity__id=activity_id,
        activity__user__id=user_id
    )

# returns a TimeSession if one exists, otherwise raises exception
def get_session(user_id, activity_id, session_id) -> TimeSession:
    
    # check if activity exists first
    try:
        TimeActivity.objects.get(pk=activity_id)
    except:
        raise ActivityNotFound(activity_id)

    session = TimeSession.objects.filter(
        id=session_id,
        activity__id=activity_id,
        activity__user__id=user_id
    ).first()
    
    if (session == None):
        raise SessionNotFound(session_id, activity_id)
    else:
        return session

def delete_session(user_id, activity_id, session_id):
    
    session = get_session(user_id, activity_id, session_id)
    session.delete(keep_parents=True)

def create_session(session: TimeSession):
    try:
        TimeActivity.objects.get(pk=session.activity)
        session.save()
    except TimeActivity.DoesNotExist:
        raise ActivityNotFound(session.pk)
    
# session describes a valid instance of TimeSession already in the db. Only non pk and fk are modified
def modify_session(session: TimeSession):
    # check if session exists
    try:
        TimeSession.objects.get(pk=session.pk)
        session.save()
    except TimeSession.DoesNotExist:
        raise SessionNotFound(session.pk, session.activity)
    

        

