def validate_status(response, expected_status=200):
    assert response.status == expected_status, f"Expected {expected_status}, got {response.status}"

def validate_json_key(response, key):
    json_data = response.json()
    assert key in json_data, f"Key '{key}' not found in response"

def validate_field_value(response, key, expected_value):
    assert response.json()[key] == expected_value, f"{key} mismatch"