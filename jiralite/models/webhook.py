from datetime import datetime
from typing import Any

from pydantic import BaseModel, Field


class WebhookSubscription(BaseModel):
    id: str
    url: str
    event_types: list[str] = Field(default_factory=list)


class WebhookDelivery(BaseModel):
    id: str
    subscription_id: str
    event_type: str
    payload: dict[str, Any] = Field(default_factory=dict)
    delivered_at: datetime
