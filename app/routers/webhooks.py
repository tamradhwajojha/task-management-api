from fastapi import APIRouter, Header, HTTPException, Request, status

router = APIRouter(prefix="/api/v1/webhooks", tags=["webhooks"])


@router.post("/demo")
async def receive_demo_webhook(
    request: Request,
    x_webhook_signature: str = Header(default=""),
) -> dict:
    # TASK M7.1: Read raw bytes and verify their HMAC-SHA256 signature before parsing JSON.
    # Use constant-time signature comparison and the configured webhook secret.
    # TASK M7.2: Validate the payload; reject bad signatures with 401 and bad JSON with 422.
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Complete M7: signed webhook receiver",
    )
