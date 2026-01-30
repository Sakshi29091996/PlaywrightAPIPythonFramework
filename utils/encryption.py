import hashlib
import hmac
import os
import base64
from cryptography.fernet import Fernet

# Generate a secure random token (for session IDs, API keys, etc.)
def generate_secure_token(length=32):
    return base64.urlsafe_b64encode(os.urandom(length)).decode("utf-8")

# Mask card numbers (show only last 4 digits)
def mask_card_number(card_number: str) -> str:
    return "*" * (len(card_number) - 4) + card_number[-4:]

# Hash sensitive data (e.g., PAN, CVV) using SHA-256
def hash_data(data: str) -> str:
    return hashlib.sha256(data.encode()).hexdigest()

# HMAC for integrity validation
def hmac_signature(secret: str, message: str) -> str:
    return hmac.new(secret.encode(), message.encode(), hashlib.sha256).hexdigest()

# Symmetric encryption/decryption (Fernet AES)
def generate_key():
    return Fernet.generate_key()

def encrypt_data(key: bytes, data: str) -> str:
    f = Fernet(key)
    return f.encrypt(data.encode()).decode()

def decrypt_data(key: bytes, token: str) -> str:
    f = Fernet(key)
    return f.decrypt(token.encode()).decode()