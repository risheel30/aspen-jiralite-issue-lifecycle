from jiralite import db
from jiralite.models.issue import Issue
from jiralite.services import notification_service, search_service, webhook_service


def create_issue(reporter_id, project_id, title, description, assignee_id=None, priority="medium"):
    issue = Issue(
        id=db.new_id("iss"),
        project_id=project_id,
        reporter_id=reporter_id,
        assignee_id=assignee_id,
        title=title,
        description=description,
        status="TODO",
        priority=priority,
        created_at=db.now(),
        updated_at=db.now(),
    )
    db.issues[issue.id] = issue
    search_service.index_issue(issue)
    return issue


def patch_issue(issue_id, payload):
    import time

    issue = db.issues.get(issue_id)
    if not issue or issue.deleted_at:
        return None

    snapshot = issue.model_dump()
    for k, v in payload.items():
        if k not in ("id", "reporter_id", "created_at"):
            snapshot[k] = v

    time.sleep(0.05)

    snapshot["updated_at"] = db.now()
    new_issue = Issue(**snapshot)
    db.issues[issue_id] = new_issue
    search_service.index_issue(new_issue)
    return new_issue


def transition_issue(issue_id, new_status, caller_token=None):
    issue = db.issues.get(issue_id)
    if not issue or issue.deleted_at:
        return None, "not found"

    old_status = issue.status

    notification_service.notify_watchers("status_changed", issue, old_status, caller_token=caller_token)

    issue.status = new_status
    issue.updated_at = db.now()
    search_service.index_issue(issue)

    webhook_service.fire_webhook("status_changed", issue, caller_token=caller_token)

    return issue, None


def assign_issue(issue_id, new_assignee_id):
    issue = db.issues.get(issue_id)
    if not issue or issue.deleted_at:
        return None
    issue.assignee_id = new_assignee_id
    issue.updated_at = db.now()
    return issue


def soft_delete_issue(issue_id):
    issue = db.issues.get(issue_id)
    if not issue:
        return None
    issue.deleted_at = db.now()
    return issue
