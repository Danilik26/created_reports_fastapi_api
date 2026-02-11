import pytest

from server_generetad_reports.core.security import (
    hash_password, verify_password, generate_token, decode_token
)
from datetime import timedelta

def test_password_hashing():
    password = "my_password"
    hash = hash_password(password)
    assert hash != password
    assert verify_password(password, hash) is True
    assert verify_password("not_password", hash) is False

def test_jwt_token_flow():
    data = {"sub": "test_user_id", "type": "access"}
    token = generate_token(data, expires_delta = timedelta(minutes = 15))

    decode = decode_token(token)
    assert decode["sub"] == "test_user_id"
    assert decode["type"] == "access"
    assert "exp" in decode

def test_decode_invalid_token():
    assert decode_token("invalid.token.string") is None