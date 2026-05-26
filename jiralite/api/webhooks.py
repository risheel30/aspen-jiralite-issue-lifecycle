from fastapi import APIRouter, Body, Depends

from jiralite import db
from jiralite.core.auth import get_current_user
from jiralite.models.webhook import WebhookSubscription


router = APIRouter()


@router.post("/webhooks", status_code=201)
def create_webhook(payload: dict = Body(...), auth=Depends(get_current_user)):
    sub = WebhookSubscription(
        id=db.new_id("sub"),
        url=payload.get("url", ""),
        event_types=payload.get("event_types", []),
    )
    db.webhook_subs[sub.id] = sub
    return sub


@router.get("/webhook-deliveries")
def list_deliveries(auth=Depends(get_current_user)):
    return list(db.webhook_deliveries.values())
