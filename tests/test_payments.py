import pytest
from utils.api_client import APIClient
from utils.validators import validate_status, validate_json_key, validate_field_value

@pytest.fixture(scope="module")
def client():
    api = APIClient()
    yield api
    api.close()

@pytest.mark.parametrize("amount,currency", [
    (100, "USD"),
    (2500, "EUR"),
    (5000, "INR")
])
def test_successful_payment(client, amount, currency):
    payload = {"amount": amount, "currency": currency, "source": "CARD", "userId": 123}
    response = client.post("/payments", payload)

    validate_status(response, 201)
    validate_json_key(response, "transactionId")
    validate_field_value(response, "status", "SUCCESS")