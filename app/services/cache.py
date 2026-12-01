from typing import Any, Optional


class TTLCache:
    """Starter interface for the in-process cache; M4 later replaces it with Redis."""

    def __init__(self) -> None:
        # TASK M4.1: Add a thread-safe mapping for values and their expiry times.
        self._entries = {}

    def get(self, key: str) -> Optional[Any]:
        # TASK M4.2: Return a live value; remove and miss when its TTL has expired.
        raise NotImplementedError("Complete M4.2: read from TTL cache")

    def set(self, key: str, value: Any, ttl_seconds: int) -> None:
        # TASK M4.3: Store a value with an expiry based on a monotonic clock.
        raise NotImplementedError("Complete M4.3: write to TTL cache")

    def clear_prefix(self, prefix: str) -> None:
        # TASK M4.4: Remove all cache keys beginning with prefix.
        raise NotImplementedError("Complete M4.4: invalidate cache prefix")


task_cache = TTLCache()
