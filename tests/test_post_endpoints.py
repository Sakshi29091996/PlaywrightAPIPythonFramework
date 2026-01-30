#Explanation: Add tests that create a post and create a user using the new data factory. Use validate_status and validators to verify responses. Keep payloads simple and assert expected keys.

import pytest
from utils.api_client import APIClient
from utils.validators import validate_status, validate_json_key, validate_field_value
from utils.data_factory import make_post_payload, make_user_payload

@pytest.fixture(scope="module")
def client():
    api = APIClient()
    yield api
    api.close()


def test_create_post(client):
    payload = make_post_payload()
    response = client.post("/posts", payload)
    validate_status(response, 201)
    validate_json_key(response, "id")


def test_create_user(client):
    payload = make_user_payload()
    response = client.post("/users", payload)
    validate_status(response, 201)
    validate_json_key(response, "id")
