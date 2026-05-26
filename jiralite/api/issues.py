from fastapi import APIRouter, Body, Depends, HTTPException

from jiralite import db
from jiralite.core.auth import get_current_user
from jiralite.services import issue_service


router = APIRouter()


@router.post("/issues", status_code=201)
def create_issue(payload: dict = Body(...), auth=Depends(get_current_user)):
    current, token = auth
    project_id = payload.get("project_id")
    if project_id not in db.projects:
        raise HTTPException(status_code=400, detail="project not found")

    issue = issue_service.create_issue(
        reporter_id=current.id,
        project_id=project_id,
        title=payload.get("title", ""),
        description=payload.get("description", ""),
        assignee_id=payload.get("assignee_id"),
        priority=payload.get("priority", "medium"),
    )
    return issue


@router.get("/issues/{issue_id}")
def get_issue(issue_id: str, auth=Depends(get_current_user)):
    issue = db.issues.get(issue_id)
    if not issue or issue.deleted_at:
        raise HTTPException(status_code=404, detail="issue not found")
    return issue


@router.patch("/issues/{issue_id}")
def patch_issue(issue_id: str, payload: dict = Body(...), auth=Depends(get_current_user)):
    issue = db.issues.get(issue_id)
    if not issue or issue.deleted_at:
        raise HTTPException(status_code=404, detail="issue not found")

    updated = issue_service.patch_issue(issue_id, payload)
    return updated


@router.delete("/issues/{issue_id}")
def delete_issue(issue_id: str, auth=Depends(get_current_user)):
    current, token = auth
    issue = db.issues.get(issue_id)
    if not issue:
        raise HTTPException(status_code=404, detail="issue not found")
    if current.id != issue.reporter_id and current.role != "admin":
        raise HTTPException(status_code=403, detail="forbidden")
    issue_service.soft_delete_issue(issue_id)
    return {"deleted": True}


@router.post("/issues/{issue_id}/transitions")
def transition(issue_id: str, payload: dict = Body(...), auth=Depends(get_current_user)):
    current, token = auth
    new_status = payload.get("to")
    issue, err = issue_service.transition_issue(issue_id, new_status, caller_token=token)
    if err == "not found":
        raise HTTPException(status_code=404, detail="issue not found")
    return issue


@router.post("/issues/{issue_id}/assign")
def assign(issue_id: str, payload: dict = Body(...), auth=Depends(get_current_user)):
    new_assignee = payload.get("assignee_id")
    if new_assignee not in db.users:
        raise HTTPException(status_code=400, detail="user not found")
    issue = issue_service.assign_issue(issue_id, new_assignee)
    if not issue:
        raise HTTPException(status_code=404, detail="issue not found")
    return issue
