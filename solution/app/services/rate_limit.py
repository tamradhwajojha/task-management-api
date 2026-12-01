from collections import defaultdict, deque
from threading import Lock
from time import monotonic
from typing import Deque, Dict

from fastapi import HTTPException, Request, status

from app.core.config import RATE_LIMIT_REQUESTS, RATE_LIMIT_WINDOW_SECONDS


class SlidingWindowRateLimiter:
    """Process-local example; use shared atomic storage when running many workers."""

    def __init__(self, limit: int, window_seconds: int) -> None:
        self.limit = limit
        self.window_seconds = window_seconds
        self._requests: Dict[str, Deque[float]] = defaultdict(deque)
        self._lock = Lock()

    def check(self, key: str) -> int:
        now = monotonic()
        cutoff = now - self.window_seconds
        with self._lock:
            timestamps = self._requests[key]
            while timestamps and timestamps[0] <= cutoff:
                timestamps.popleft()
            if len(timestamps) >= self.limit:
                return max(1, int(timestamps[0] + self.window_seconds - now))
            timestamps.append(now)
            return 0


auth_rate_limiter = SlidingWindowRateLimiter(
    RATE_LIMIT_REQUESTS, RATE_LIMIT_WINDOW_SECONDS
)


def limit_auth_requests(request: Request) -> None:
    client_host = request.client.host if request.client else "unknown"
    retry_after = auth_rate_limiter.check(client_host)
    if retry_after:
        raise HTTPException(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            detail="Too many authentication attempts; try again later",
            headers={"Retry-After": str(retry_after)},
        )
