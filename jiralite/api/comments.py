from fastapi import APIRouter, Body, Depends, HTTPException

from jiralite import db
from jiralite.core.auth import get_current_user
from jiralite.models.comment import Comment


router = APIRouter()


@router.post("/issues/{issue_id}/comments", status_code=201)
def create_comment(issue_id: str, payload: dict = Body(...), auth=Depends(get_current_user)):
    current, token = auth
    issue = db.issues.get(issue_id)
    if not issue or issue.deleted_at:
        raise HTTPException(status_code=404, detail="issue not found")

    visibility = payload.get("visibility", "public")
    if visibility not in ("public", "internal"):
        visibility = "public"

    comment = Comment(
        id=db.new_id("cmt"),
        issue_id=issue_id,
        author_id=current.id,
        body=payload.get("body", ""),
        visibility=visibility,
        created_at=db.now(),
    )
    db.comments[comment.id] = comment
    return comment


@router.get("/issues/{issue_id}/comments")
def list_comments(issue_id: str, auth=Depends(get_current_user)):
    out = [c for c in db.comments.values() if c.issue_id == issue_id]
    return out


@router.delete("/comments/{comment_id}")
def delete_comment(comment_id: str, auth=Depends(get_current_user)):
    current, token = auth
    comment = db.comments.get(comment_id)
    if not comment:
        raise HTTPException(status_code=404, detail="comment not found")
    if current.id != comment.author_id and current.role != "admin":
        raise HTTPException(status_code=403, detail="forbidden")
    del db.comments[comment_id]
    return {"deleted": True}
