from fastapi import APIRouter, Depends, HTTPException

from jiralite import db
from jiralite.core.auth import get_current_user
from jiralite.models.watcher import Watcher


router = APIRouter()


@router.post("/issues/{issue_id}/watch")
def watch(issue_id: str, auth=Depends(get_current_user)):
    current, token = auth
    issue = db.issues.get(issue_id)
    if not issue or issue.deleted_at:
        raise HTTPException(status_code=404, detail="issue not found")

    w = Watcher(
        id=db.new_id("watch"),
        issue_id=issue_id,
        user_id=current.id,
    )
    db.watchers[w.id] = w
    return w
