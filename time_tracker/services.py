#Services handle business operations.

from models import TimeSession


def get_sessions(user_id, activity_id) -> list[TimeSession]:
    return TimeSession.objects.filter(
        activity__id=activity_id,
        activity__user__id=user_id
    )

# returns a TimeSession if one exists, otherwise None
def get_session(user_id, activity_id, session_id) -> TimeSession | None:
    return TimeSession.objects.filter(
        id=session_id,
        activity__id=activity_id,
        activity__user__id=user_id
    ).first()
