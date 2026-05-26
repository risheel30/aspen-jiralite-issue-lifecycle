from datetime import datetime

from pydantic import BaseModel


class Comment(BaseModel):
    id: str
    issue_id: str
    author_id: str
    body: str
    visibility: str = "public"
    created_at: datetime
