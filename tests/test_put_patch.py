#Explanation: Add tests for PUT and PATCH operations using make_post_payload. These assume endpoints accept updates at /posts/{id} returning 200 and reflecting updated fields.

import pytest
from utils.api_client import APIClient
from utils.validators import validate_status, validate_json_key, validate_field_value
from utils.data_factory import make_post_payload

@pytest.fixture(scope="module")
def client():
    api = APIClient()
    yield api
    api.close()


def test_put_update_post(client):
    # Create a post first
    create_resp = client.post("/posts", make_post_payload())
    validate_status(create_resp, 201)
    post_id = create_resp.json().get("id")

    updated = {"title": "Updated Title", "body": "Updated body", "userId": 1}
    resp = client.put(f"/posts/{post_id}", updated)
    validate_status(resp, 200)
    validate_field_value(resp, "title", "Updated Title")


def test_patch_update_post(client):
    create_resp = client.post("/posts", make_post_payload())
    validate_status(create_resp, 201)
    post_id = create_resp.json().get("id")

    patch = {"title": "Patched Title"}
    resp = client.patch(f"/posts/{post_id}", patch)
    validate_status(resp, 200)
    validate_field_value(resp, "title", "Patched Title")
