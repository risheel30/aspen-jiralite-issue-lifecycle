from pydantic import BaseModel


class Watcher(BaseModel):
    id: str
    issue_id: str
    user_id: str
