from fastapi import APIRouter, WebSocket, WebSocketDisconnect, Depends
from server_generetad_reports.core.websoket_manager import manager

from server_generetad_reports.worck_db.models.model_user import UserModel
from server_generetad_reports.core.security import get_current_user_ws


router = APIRouter(prefix = "/ws/v1", tags = ["WS_MESSAGES"])


@router.websocket("/ws/notifications")
async def websoket_endpoint(
    websoket: WebSocket,
    user: UserModel = Depends(get_current_user_ws)
):
    if user is None:
        return 
    
    user_id_str = str(user.id)
    await manager.connect(user_id_str, websoket)

    try:
        while True:
            await websoket.receive_text()

    except Exception:
        manager.disconnect(user_id_str)