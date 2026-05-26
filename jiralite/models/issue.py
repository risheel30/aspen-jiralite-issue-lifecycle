from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class Issue(BaseModel):
    id: str
    project_id: str
    reporter_id: str
    assignee_id: Optional[str] = None
    title: str
    description: str = ""
    status: str = "TODO"
    priority: str = "medium"
    created_at: datetime
    updated_at: datetime
    deleted_at: Optional[datetime] = None
