from fastapi import APIRouter, Depends

from jiralite import db
from jiralite.core.auth import get_current_user


router = APIRouter()


@router.get("/notifications")
def list_notifications(auth=Depends(get_current_user)):
    current, token = auth
    out = [n for n in db.notifications.values() if n.user_id == current.id]
    return out
