import pytest
from utils.api_client import APIClient
from utils.validators import validate_status, validate_json_key, validate_field_value

def test_refund_payment(client):
    # Assume transactionId is retrieved from a prior payment
    transaction_id = "12345"
    response = client.post("/refunds", {"transactionId": transaction_id})

    validate_status(response, 200)
    validate_json_key(response, "refundId")
    validate_field_value(response, "status", "REFUNDED")
