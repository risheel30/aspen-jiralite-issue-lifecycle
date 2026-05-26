from jiralite import db
from jiralite.models.notification import Notification


def notify_watchers(event_type, issue, snapshot_status, caller_token=None):
    watchers = [w for w in db.watchers.values() if w.issue_id == issue.id]

    for w in watchers:
        notif = Notification(
            id=db.new_id("notif"),
            user_id=w.user_id,
            issue_id=issue.id,
            event_type=event_type,
            issue_status=snapshot_status,
            body={
                "title": issue.title,
                "status": snapshot_status,
            },
            session_token=caller_token,
            created_at=db.now(),
        )
        db.notifications[notif.id] = notif
