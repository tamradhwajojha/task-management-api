from typing import Dict


class EventBus:
    """In-process starter event bus; not shared between multiple server processes."""

    def __init__(self) -> None:
        # TASK M6.1: Prepare a mapping from owner ID to that owner's subscriber queues.
        self._subscribers = {}

    def subscribe(self, owner_id: str):
        # TASK M6.2: Create and register a bounded asyncio queue for one user.
        raise NotImplementedError("Complete M6.2: subscribe to user events")

    def unsubscribe(self, owner_id: str, queue) -> None:
        # TASK M6.3: Remove a queue and remove the user key when no subscribers remain.
        raise NotImplementedError("Complete M6.3: unsubscribe from user events")

    async def publish(self, owner_id: str, event: Dict) -> None:
        # TASK M6.4: Publish only to this owner's queues; bound memory for slow clients.
        raise NotImplementedError("Complete M6.4: publish a user-scoped event")


event_bus = EventBus()
