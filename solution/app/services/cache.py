from threading import RLock
from time import monotonic
from typing import Any, Dict, Optional, Tuple


class TTLCache:
    """A deliberately small process-local cache for the Redis learning exercise."""

    def __init__(self) -> None:
        self._entries: Dict[str, Tuple[float, Any]] = {}
        self._lock = RLock()

    def get(self, key: str) -> Optional[Any]:
        with self._lock:
            entry = self._entries.get(key)
            if entry is None:
                return None
            expires_at, value = entry
            if expires_at <= monotonic():
                del self._entries[key]
                return None
            return value

    def set(self, key: str, value: Any, ttl_seconds: int) -> None:
        with self._lock:
            self._entries[key] = (monotonic() + ttl_seconds, value)

    def clear_prefix(self, prefix: str) -> None:
        with self._lock:
            for key in list(self._entries):
                if key.startswith(prefix):
                    del self._entries[key]


task_cache = TTLCache()
