from jiralite import db


def index_issue(issue):
    db.search_index[issue.id] = {
        "id": issue.id,
        "title": issue.title,
        "description": issue.description,
        "status": issue.status,
    }


def search(query):
    if not query:
        return []
    out = []
    q = query.lower()
    for entry in db.search_index.values():
        text = (entry.get("title", "") + " " + entry.get("description", "")).lower()
        if q in text:
            out.append(entry)
    return out
