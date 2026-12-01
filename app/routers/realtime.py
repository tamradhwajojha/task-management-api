from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from fastapi.responses import StreamingResponse

router = APIRouter(tags=["realtime"])


@router.websocket("/ws/echo")
async def websocket_echo(websocket: WebSocket) -> None:
    # TASK M6.5: Accept, receive text, send an echo, and handle client disconnects.
    await websocket.close(code=1013, reason="Complete M6.5: WebSocket echo")


async def task_event_stream(owner_id: str):
    # TASK M6.6: Subscribe to this user's event queue and yield valid SSE frames.
    # Always unsubscribe in a finally block when the client disconnects.
    raise NotImplementedError("Complete M6.6: SSE event generator")
    yield ""


@router.get("/api/v1/events/tasks")
async def task_events():
    # TASK M6.7: Require an authenticated user and stream only that user's events.
    # Return StreamingResponse with media_type="text/event-stream".
    return StreamingResponse(
        iter(["event stream not implemented\n\n"]),
        status_code=501,
        media_type="text/event-stream",
    )
