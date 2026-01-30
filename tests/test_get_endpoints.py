import pytest
from utils.api_client import APIClient
from utils.validators import validate_status, validate_json_key

@pytest.fixture(scope="module")
def client():
    api = APIClient()
    yield api
    api.close()

def test_get_all_posts(client):
    response = client.get("/posts")
    validate_status(response, 200)
    assert isinstance(response.json(), list)

def test_get_single_post(client):
    response = client.get("/posts/1")
    validate_status(response, 200)
    validate_json_key(response, "id")
    assert response.json()["id"] == 1