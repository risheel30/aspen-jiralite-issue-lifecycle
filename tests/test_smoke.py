def _new_issue(client, auth, title="ticket one"):
    r = client.post(
        "/issues",
        headers=auth,
        json={"project_id": "proj-alpha", "title": title, "description": "details"},
    )
    assert r.status_code == 201, r.text
    return r.json()


def test_root_works(client):
    r = client.get("/")
    assert r.status_code == 200
    assert r.json()["name"] == "jiralite"


def test_create_issue_needs_auth(client):
    r = client.post("/issues", json={"project_id": "proj-alpha", "title": "x"})
    assert r.status_code == 401


def test_create_issue_works(client, auth_risheel):
    iss = _new_issue(client, auth_risheel)
    assert iss["reporter_id"] == "risheel-uuid"
    assert iss["status"] == "TODO"


def test_create_issue_bad_project(client, auth_risheel):
    r = client.post("/issues", headers=auth_risheel, json={"project_id": "nope", "title": "x"})
    assert r.status_code == 400


def test_get_issue(client, auth_risheel):
    iss = _new_issue(client, auth_risheel)
    r = client.get(f"/issues/{iss['id']}", headers=auth_risheel)
    assert r.status_code == 200
    assert r.json()["id"] == iss["id"]


def test_get_unknown_issue(client, auth_risheel):
    r = client.get("/issues/iss-bogus", headers=auth_risheel)
    assert r.status_code == 404


def test_patch_issue_title(client, auth_risheel):
    iss = _new_issue(client, auth_risheel)
    r = client.patch(f"/issues/{iss['id']}", headers=auth_risheel, json={"title": "new title"})
    assert r.status_code == 200
    assert r.json()["title"] == "new title"


def test_delete_issue_as_reporter(client, auth_risheel):
    iss = _new_issue(client, auth_risheel)
    r = client.delete(f"/issues/{iss['id']}", headers=auth_risheel)
    assert r.status_code == 200


def test_delete_issue_as_other_user_forbidden(client, auth_risheel, auth_vaibhav):
    iss = _new_issue(client, auth_risheel)
    r = client.delete(f"/issues/{iss['id']}", headers=auth_vaibhav)
    assert r.status_code == 403


def test_assign_issue(client, auth_risheel):
    iss = _new_issue(client, auth_risheel)
    r = client.post(
        f"/issues/{iss['id']}/assign",
        headers=auth_risheel,
        json={"assignee_id": "vaibhav-uuid"},
    )
    assert r.status_code == 200
    assert r.json()["assignee_id"] == "vaibhav-uuid"


def test_assign_unknown_user(client, auth_risheel):
    iss = _new_issue(client, auth_risheel)
    r = client.post(
        f"/issues/{iss['id']}/assign",
        headers=auth_risheel,
        json={"assignee_id": "unknown-uuid"},
    )
    assert r.status_code == 400


def test_transition_to_in_progress(client, auth_risheel):
    iss = _new_issue(client, auth_risheel)
    r = client.post(
        f"/issues/{iss['id']}/transitions",
        headers=auth_risheel,
        json={"to": "IN_PROGRESS"},
    )
    assert r.status_code == 200
    assert r.json()["status"] == "IN_PROGRESS"


def test_create_public_comment(client, auth_risheel):
    iss = _new_issue(client, auth_risheel)
    r = client.post(
        f"/issues/{iss['id']}/comments",
        headers=auth_risheel,
        json={"body": "looks good", "visibility": "public"},
    )
    assert r.status_code == 201
    assert r.json()["visibility"] == "public"


def test_list_comments(client, auth_risheel):
    iss = _new_issue(client, auth_risheel)
    client.post(
        f"/issues/{iss['id']}/comments",
        headers=auth_risheel,
        json={"body": "one"},
    )
    r = client.get(f"/issues/{iss['id']}/comments", headers=auth_risheel)
    assert r.status_code == 200
    assert len(r.json()) == 1


def test_delete_own_comment(client, auth_risheel):
    iss = _new_issue(client, auth_risheel)
    c = client.post(
        f"/issues/{iss['id']}/comments",
        headers=auth_risheel,
        json={"body": "to remove"},
    ).json()
    r = client.delete(f"/comments/{c['id']}", headers=auth_risheel)
    assert r.status_code == 200


def test_watch_issue(client, auth_risheel, auth_manthan):
    iss = _new_issue(client, auth_risheel)
    r = client.post(f"/issues/{iss['id']}/watch", headers=auth_manthan)
    assert r.status_code == 200
    assert r.json()["user_id"] == "manthan-uuid"


def test_notifications_empty_initially(client, auth_manthan):
    r = client.get("/notifications", headers=auth_manthan)
    assert r.status_code == 200
    assert r.json() == []


def test_register_webhook(client, auth_diya):
    r = client.post(
        "/webhooks",
        headers=auth_diya,
        json={"url": "https://example.test/hook", "event_types": ["status_changed"]},
    )
    assert r.status_code == 201


def test_search_returns_indexed(client, auth_risheel):
    _new_issue(client, auth_risheel, title="bug in login flow")
    r = client.get("/search?q=login", headers=auth_risheel)
    assert r.status_code == 200
    assert len(r.json()) == 1
