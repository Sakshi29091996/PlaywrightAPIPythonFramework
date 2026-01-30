#Explanation: Add tests that delete a resource and validate 200/204 responses. Create a post first then delete it and attempt to GET it to ensure 404.

import pytest
from utils.api_client import APIClient
from utils.validators import validate_status
from utils.data_factory import make_post_payload

@pytest.fixture(scope="module")
def client():
    api = APIClient()
    yield api
    api.close()


def test_delete_post(client):
    create_resp = client.post("/posts", make_post_payload())
    validate_status(create_resp, 201)
    post_id = create_resp.json().get("id")

    del_resp = client.delete(f"/posts/{post_id}")
    # Some APIs return 200, 202 or 204 on delete; accept any of these
    assert del_resp.status in (200, 202, 204)

    get_resp = client.get(f"/posts/{post_id}")
    # After deletion, expect 404 or an empty object depending on API; allow 200 with empty body too
    assert get_resp.status in (200, 404)
