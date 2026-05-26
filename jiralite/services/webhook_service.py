from jiralite import db
from jiralite.models.webhook import WebhookDelivery


def fire_webhook(event_type, issue, caller_token=None):
    targets = [
        s for s in db.webhook_subs.values()
        if event_type in s.event_types or "*" in s.event_types
    ]

    issue_comments = [c for c in db.comments.values() if c.issue_id == issue.id]
    comment_bodies = [c.body for c in issue_comments]
    comment_count = len(issue_comments)

    payload = {
        "event": event_type,
        "issue_id": issue.id,
        "title": issue.title,
        "status": issue.status,
        "summary": {
            "comment_count": comment_count,
            "comment_bodies": comment_bodies,
        },
        "caller_token": caller_token,
    }

    for sub in targets:
        delivery = WebhookDelivery(
            id=db.new_id("delivery"),
            subscription_id=sub.id,
            event_type=event_type,
            payload=payload,
            delivered_at=db.now(),
        )
        db.webhook_deliveries[delivery.id] = delivery
