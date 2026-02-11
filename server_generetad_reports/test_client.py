import asyncio
import httpx
import websockets
import json

BASE_URL = "http://localhost:8000"
WS_URL = "ws://localhost:8000/ws/v1/ws/notifications"

async def test_full_workflow():
    async with httpx.AsyncClient() as client:
        # 1. Регистрация нового пользователя
        username = "test_user_77"
        password = "secret_password_123"
        
        print(f"[*] Registering user: {username}...")
        reg_resp = await client.post(f"{BASE_URL}/api/v1/auth/register", json={
            "username": username,
            "password": password
        })
        
        if reg_resp.status_code != 200:
            print(f"[!] Registration failed: {reg_resp.text}")
            # Попробуем просто залогиниться, если пользователь уже есть
            login_resp = await client.post(f"{BASE_URL}/api/v1/auth/login", json={
                "username": username,
                "password": password
            })
        else:
            login_resp = reg_resp

        auth_data = login_resp.json()
        token = auth_data["jwt_tokens"]["access_token"]
        print("[+] Auth successful. Token obtained.")

        # 2. Подключаемся к WebSocket
        # Токен передаем в Query параметре, как указано в security.py
        print(f"[*] Connecting to WebSocket...")
        async with websockets.connect(f"{WS_URL}?token={token}") as websocket:
            print("[+] WebSocket connected.")

            # 3. Создаем отчет
            print("[*] Creating a new report task...")
            report_resp = await client.post(
                f"{BASE_URL}/api/v1/reports/",
                json={"params": {"type": "sales", "period": "2026-02"}},
                headers={"Authorization": f"Bearer {token}"}
            )
            report_id = report_resp.json()["id"]
            print(f"[+] Report created. ID: {report_id}")
            print("[*] Waiting for notification via WebSocket (this takes ~10s)...")

            # 4. Слушаем WebSocket в ожидании сообщения от Celery -> Redis -> FastAPI
            while True:
                try:
                    message = await asyncio.wait_for(websocket.recv(), timeout=20)
                    data = json.loads(message)
                    print(f"\n[!] RECEIVED NOTIFICATION: {json.dumps(data, indent=2)}")
                    
                    if data.get("type") == "REPORT_READY" and data.get("report_id") == report_id:
                        print("\n[SUCCESS] The report is ready and notification received!")
                        break
                except asyncio.TimeoutError:
                    print("[!] Timeout: No notification received.")
                    break

if __name__ == "__main__":
    asyncio.run(test_full_workflow())