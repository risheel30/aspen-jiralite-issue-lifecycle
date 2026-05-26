from fastapi import FastAPI

from jiralite.api import comments, issues, notifications, search, watchers, webhooks


app = FastAPI()
app.include_router(issues.router)
app.include_router(comments.router)
app.include_router(watchers.router)
app.include_router(notifications.router)
app.include_router(webhooks.router)
app.include_router(search.router)


@app.get("/")
def root():
    return {"name": "jiralite", "status": "ok"}
