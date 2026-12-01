import json
from typing import AsyncIterator

from fastapi import APIRouter, Depends, WebSocket, WebSocketDisconnect
from fastapi.responses import StreamingResponse

from app.core.dependencies import get_current_user
from app.schemas import UserPublic
from app.services.events import event_bus

router = APIRouter(tags=["realtime"])


@router.websocket("/ws/echo")
async def websocket_echo(websocket: WebSocket) -> None:
    await websocket.accept()
    try:
        while True:
            message = await websocket.receive_text()
            await websocket.send_text("Echo: {}".format(message))
    except WebSocketDisconnect:
        return


async def task_event_stream(owner_id: str) -> AsyncIterator[str]:
    queue = event_bus.subscribe(owner_id)
    try:
        yield ": connected\n\n"
        while True:
            event = await queue.get()
            yield "data: {}\n\n".format(json.dumps(event))
    finally:
        event_bus.unsubscribe(owner_id, queue)


@router.get("/api/v1/events/tasks")
async def task_events(current_user: UserPublic = Depends(get_current_user)) -> StreamingResponse:
    return StreamingResponse(
        task_event_stream(current_user.id),
        media_type="text/event-stream",
        headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"},
    )
