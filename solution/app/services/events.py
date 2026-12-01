import asyncio
from typing import Dict, Set


class EventBus:
    """Process-local broadcast; replace with a shared broker for multiple workers."""

    def __init__(self) -> None:
        self._subscribers: Dict[str, Set[asyncio.Queue]] = {}

    def subscribe(self, owner_id: str) -> asyncio.Queue:
        queue = asyncio.Queue(maxsize=100)
        self._subscribers.setdefault(owner_id, set()).add(queue)
        return queue

    def unsubscribe(self, owner_id: str, queue: asyncio.Queue) -> None:
        queues = self._subscribers.get(owner_id)
        if queues is None:
            return
        queues.discard(queue)
        if not queues:
            del self._subscribers[owner_id]

    async def publish(self, owner_id: str, event: Dict) -> None:
        for queue in tuple(self._subscribers.get(owner_id, ())):
            if queue.full():
                queue.get_nowait()
            queue.put_nowait(event)


event_bus = EventBus()
