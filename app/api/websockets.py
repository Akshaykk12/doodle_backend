from fastapi import WebSocket, APIRouter, WebSocketDisconnect
from app.services.drawing_service import DrawingService
from app.domain.stroke import Stroke
from app.api.connection_manager import ConnectionManager

router = APIRouter()
service = DrawingService()
manager = ConnectionManager()

@router.websocket("/ws")
async def websocket_endpoint(ws: WebSocket):
    await manager.connect(ws)

    try:
        while True:
            data = await ws.receive_json()
            stroke = Stroke(**data)

            service.add_stroke(stroke)

            await manager.broadcast(data)

    except WebSocketDisconnect:
        manager.disconnect(ws)