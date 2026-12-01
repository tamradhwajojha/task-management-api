from fastapi import HTTPException, Request, status

from app.core.config import RATE_LIMIT_REQUESTS, RATE_LIMIT_WINDOW_SECONDS


class SlidingWindowRateLimiter:
    """In-memory exercise. Replace with shared atomic Redis state in the extension lab."""

    def __init__(self, limit: int, window_seconds: int) -> None:
        self.limit = limit
        self.window_seconds = window_seconds
        # TASK M5.1: Initialize a lock and per-client timestamp queues.

    def check(self, key: str) -> int:
        # TASK M5.2: Remove expired timestamps, allow requests under limit, otherwise
        # return a positive number of seconds until the oldest request expires.
        raise NotImplementedError("Complete M5.2: sliding-window rate check")


auth_rate_limiter = SlidingWindowRateLimiter(
    RATE_LIMIT_REQUESTS, RATE_LIMIT_WINDOW_SECONDS
)


def limit_auth_requests(request: Request) -> None:
    # TASK M5.3: Use the client host as a key and raise HTTP 429 with Retry-After
    # when auth_rate_limiter.check() reports the request should be delayed.
    raise NotImplementedError("Complete M5.3: authentication rate-limit dependency")
