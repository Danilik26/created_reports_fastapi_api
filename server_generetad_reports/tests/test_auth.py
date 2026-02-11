import pytest
from httpx import AsyncClient

@pytest.mark.asyncio
async def test_register_and_login(ac: AsyncClient):
    user_data = {
        "username": "test_tester2",
        "password": "12344354345."
    }

    response = await ac.post("/api/v1/auth/register", json = user_data)

    assert response.status_code == 200
    data = response.json()
    assert data["user"]["username"] == user_data["username"]
    assert "jwt_token" in data

    login_response = await ac.post("/api/v1/auth/login", json = user_data)
    assert login_response.status_code == 200
    assert "access_token" in login_response.json()["jwt_tokens"]

@pytest.mark.asyncio
async def test_login_wrong_password(ac: AsyncClient):
    user_data = {
        "username": "test_tester2",
        "password": "1234.32445345"
    }

    response = await ac.post("/api/v1/auth/register", json = user_data)
    assert response.status_code == 401