import hashlib
import hmac
import json

from fastapi import APIRouter, Header, HTTPException, Request, status

from app.core.config import WEBHOOK_SECRET
from app.schemas import WebhookPayload

router = APIRouter(prefix="/api/v1/webhooks", tags=["webhooks"])


@router.post("/demo")
async def receive_demo_webhook(
    request: Request,
    x_webhook_signature: str = Header(default=""),
) -> dict:
    raw_body = await request.body()
    expected = hmac.new(
        WEBHOOK_SECRET.encode("utf-8"), raw_body, hashlib.sha256
    ).hexdigest()
    if not hmac.compare_digest(expected, x_webhook_signature):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid webhook signature",
        )

    try:
        payload = WebhookPayload(**json.loads(raw_body))
    except (json.JSONDecodeError, TypeError, ValueError):
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Invalid webhook payload",
        )
    return {"received": True, "event_id": payload.event_id}
