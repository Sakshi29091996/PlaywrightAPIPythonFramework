from utils.encryption import mask_card_number, generate_secure_token, hash_data, encrypt_data, decrypt_data, generate_key

def test_mask_card_number():
    card = "4111111111111111"
    masked = mask_card_number(card)
    assert masked.endswith("1111")
    assert masked.startswith("************")

def test_generate_secure_token():
    token = generate_secure_token()
    assert len(token) > 20

def test_hash_data():
    hashed = hash_data("4111111111111111")
    assert len(hashed) == 64  # SHA-256 hex length

def test_encrypt_decrypt():
    key = generate_key()
    encrypted = encrypt_data(key, "SensitiveData")
    decrypted = decrypt_data(key, encrypted)
    assert decrypted == "SensitiveData"