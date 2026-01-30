import pytest

# ---------- GET Tests ----------
def test_get_all_posts(api_context):
    response = api_context.get("/posts")
    assert response.ok
    assert isinstance(response.json(), list)

def test_get_single_post(api_context):
    response = api_context.get("/posts/1")
    assert response.ok
    assert response.json()["id"] == 1

def test_get_invalid_post(api_context):
    response = api_context.get("/posts/9999")
    assert response.status == 404

# ---------- POST Tests ----------
def test_create_post(api_context):
    payload = {"title": "foo", "body": "bar", "userId": 1}
    response = api_context.post("/posts", data=payload)
    assert response.status == 201
    assert response.json()["title"] == "foo"

def test_create_post_missing_field(api_context):
    payload = {"title": "foo"}  # Missing body/userId
    response = api_context.post("/posts", data=payload)
    assert response.status in [400, 422]

# ---------- PUT Tests ----------
def test_update_post(api_context):
    payload = {"id": 1, "title": "updated", "body": "new body", "userId": 1}
    response = api_context.put("/posts/1", data=payload)
    assert response.ok
    assert response.json()["title"] == "updated"

def test_update_nonexistent_post(api_context):
    payload = {"id": 9999, "title": "ghost"}
    response = api_context.put("/posts/9999", data=payload)
    assert response.status in [404, 400]

# ---------- PATCH Tests ----------
def test_patch_post(api_context):
    payload = {"title": "patched title"}
    response = api_context.patch("/posts/1", data=payload)
    assert response.ok
    assert response.json()["title"] == "patched title"

def test_patch_invalid_post(api_context):
    payload = {"title": "patched"}
    response = api_context.patch("/posts/9999", data=payload)
    assert response.status in [404, 400]

# ---------- DELETE Tests ----------
def test_delete_post(api_context):
    response = api_context.delete("/posts/1")
    assert response.status in [200, 204]

def test_delete_nonexistent_post(api_context):
    response = api_context.delete("/posts/9999")
    assert response.status in [404, 400]