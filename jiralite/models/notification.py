from datetime import datetime
from typing import Any, Optional

from pydantic import BaseModel, Field


class Notification(BaseModel):
    id: str
    user_id: str
    issue_id: str
    event_type: str
    issue_status: str
    body: dict[str, Any] = Field(default_factory=dict)
    session_token: Optional[str] = None
    created_at: datetime
