import uuid
from datetime import datetime

from jiralite.models.user import User


users = {}
sessions = {}
projects = {}
issues = {}
comments = {}
watchers = {}
webhook_subs = {}
webhook_deliveries = {}
notifications = {}
search_index = {}


def reset():
    users.clear()
    sessions.clear()
    projects.clear()
    issues.clear()
    comments.clear()
    watchers.clear()
    webhook_subs.clear()
    webhook_deliveries.clear()
    notifications.clear()
    search_index.clear()
    seed()


def seed():
    risheel = User(id="risheel-uuid", email="risheel@example.com", name="Risheel", role="lead")
    vaibhav = User(id="vaibhav-uuid", email="vaibhav@example.com", name="Vaibhav", role="dev")
    manthan = User(id="manthan-uuid", email="manthan@example.com", name="Manthan", role="viewer")
    diya = User(id="diya-uuid", email="diya@example.com", name="Diya", role="admin")

    for u in (risheel, vaibhav, manthan, diya):
        users[u.id] = u
        sessions[f"token-{u.id}"] = u.id

    projects["proj-alpha"] = {
        "id": "proj-alpha",
        "name": "Alpha",
        "lead_id": "risheel-uuid",
        "member_ids": ["risheel-uuid", "vaibhav-uuid"],
    }


def new_id(prefix):
    return f"{prefix}-{uuid.uuid4().hex[:8]}"


def now():
    return datetime.now()


seed()
