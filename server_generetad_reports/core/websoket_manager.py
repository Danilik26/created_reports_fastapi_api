from fastapi import WebSocket
from typing import Any
import json

class ConnectionManager:
    def __init__(self):
        self.active_conection: dict[str, Any] = {}

    async def connect(self, user_id: str, websoket: WebSocket):
        await websoket.accept()
        self.active_conection[user_id] = websoket

    def disconnect(self, user_id: str):
        if user_id in self.active_conection:
            del self.active_conection[user_id]

    async def send_personal_message(self, user_id: str, message: Any):
        if user_id in self.active_conection:
            websoket = self.active_conection[user_id]
            await websoket.send_json(message)

manager = ConnectionManager()