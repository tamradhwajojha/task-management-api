import hashlib
import hmac
import json
import os
import unittest
import time
import asyncio
from uuid import uuid4
from unittest.mock import patch

os.environ.setdefault(
    "JWT_SECRET", "test-jwt-secret-with-enough-length-for-unit-testing"
)
os.environ.setdefault(
    "WEBHOOK_SECRET", "test-webhook-secret-with-enough-length-for-unit-testing"
)

from fastapi.testclient import TestClient

from app.core.config import WEBHOOK_SECRET
from app.main import app
from app.services import rate_limit
from app.services.events import EventBus
from app.services.rate_limit import SlidingWindowRateLimiter

client = TestClient(app)


class ApiLearningFlowTests(unittest.TestCase):
    def setUp(self) -> None:
        limiter_patcher = patch.object(
            rate_limit,
            "auth_rate_limiter",
            SlidingWindowRateLimiter(limit=100, window_seconds=60),
        )
        limiter_patcher.start()
        self.addCleanup(limiter_patcher.stop)

        self.email = "learner-{}@example.com".format(uuid4())
        self.password = "correct-horse-battery"
        response = client.post(
            "/api/v1/auth/register",
            json={"email": self.email, "password": self.password},
        )
        self.assertEqual(response.status_code, 201)
        login = client.post(
            "/api/v1/auth/token",
            json={"email": self.email, "password": self.password},
        )
        self.assertEqual(login.status_code, 200)
        self.headers = {
            "Authorization": "Bearer {}".format(
                login.json()["access_token"]
            )
        }

    def test_authentication_and_owner_scoped_paginated_tasks(self) -> None:
        self.assertEqual(client.get("/api/v1/tasks").status_code, 401)

        first = client.post(
            "/api/v1/tasks",
            json={"title": "Learn dependency injection"},
            headers=self.headers,
        )
        second = client.post(
            "/api/v1/tasks",
            json={"title": "Learn pagination"},
            headers=self.headers,
        )
        self.assertEqual(first.status_code, 201)
        self.assertEqual(second.status_code, 201)

        page = client.get(
            "/api/v1/tasks?limit=1&offset=0", headers=self.headers
        )
        self.assertEqual(page.status_code, 200)
        self.assertEqual(page.json()["total"], 2)
        self.assertEqual(len(page.json()["items"]), 1)

        other_email = "other-{}@example.com".format(uuid4())
        client.post(
            "/api/v1/auth/register",
            json={"email": other_email, "password": self.password},
        )
        other_login = client.post(
            "/api/v1/auth/token",
            json={"email": other_email, "password": self.password},
        )
        other_headers = {
            "Authorization": "Bearer {}".format(
                other_login.json()["access_token"]
            )
        }
        hidden_task = client.get(
            "/api/v1/tasks/{}".format(first.json()["id"]),
            headers=other_headers,
        )
        self.assertEqual(hidden_task.status_code, 404)

    def test_task_write_invalidates_cached_page(self) -> None:
        initial = client.get("/api/v1/tasks", headers=self.headers)
        self.assertEqual(initial.json()["total"], 0)
        client.post(
            "/api/v1/tasks",
            json={"title": "Cache invalidation"},
            headers=self.headers,
        )
        updated = client.get("/api/v1/tasks", headers=self.headers)
        self.assertEqual(updated.json()["total"], 1)

    def test_webhook_requires_signature_of_exact_body(self) -> None:
        body = json.dumps(
            {"event_id": "event-1", "event_type": "demo.created", "data": {}},
            separators=(",", ":"),
        ).encode("utf-8")
        signature = hmac.new(
            WEBHOOK_SECRET.encode("utf-8"), body, hashlib.sha256
        ).hexdigest()
        accepted = client.post(
            "/api/v1/webhooks/demo",
            content=body,
            headers={"X-Webhook-Signature": signature},
        )
        rejected = client.post(
            "/api/v1/webhooks/demo",
            content=body + b" ",
            headers={"X-Webhook-Signature": signature},
        )
        self.assertEqual(accepted.status_code, 200)
        self.assertEqual(rejected.status_code, 401)

    def test_invalid_pagination_is_rejected(self) -> None:
        response = client.get(
            "/api/v1/tasks?limit=0", headers=self.headers
        )
        self.assertEqual(response.status_code, 422)

    def test_jobs_are_owned_by_the_requesting_user(self) -> None:
        created = client.post("/api/v1/jobs", headers=self.headers)
        self.assertEqual(created.status_code, 202)
        job_id = created.json()["id"]
        own_job = client.get(
            "/api/v1/jobs/{}".format(job_id), headers=self.headers
        )
        self.assertEqual(own_job.status_code, 200)
        self.assertEqual(own_job.json()["status"], "completed")

        other_email = "other-{}@example.com".format(uuid4())
        client.post(
            "/api/v1/auth/register",
            json={"email": other_email, "password": self.password},
        )
        other_login = client.post(
            "/api/v1/auth/token",
            json={"email": other_email, "password": self.password},
        )
        other_headers = {
            "Authorization": "Bearer {}".format(
                other_login.json()["access_token"]
            )
        }
        hidden_job = client.get(
            "/api/v1/jobs/{}".format(job_id), headers=other_headers
        )
        self.assertEqual(hidden_job.status_code, 404)

    def test_sse_requires_authentication_and_websocket_echoes(self) -> None:
        self.assertEqual(client.get("/api/v1/events/tasks").status_code, 401)
        with client.websocket_connect("/ws/echo") as websocket:
            websocket.send_text("hello")
            self.assertEqual(websocket.receive_text(), "Echo: hello")

    def test_authentication_rate_limit_returns_retry_after(self) -> None:
        with patch.object(
            rate_limit,
            "auth_rate_limiter",
            SlidingWindowRateLimiter(limit=1, window_seconds=60),
        ):
            payload = {"email": "missing@example.com", "password": "nope"}
            first = client.post("/api/v1/auth/token", json=payload)
            second = client.post("/api/v1/auth/token", json=payload)
        self.assertEqual(first.status_code, 401)
        self.assertEqual(second.status_code, 429)
        self.assertIn("Retry-After", second.headers)


class RateLimiterTests(unittest.TestCase):
    def test_sliding_window_blocks_and_allows_after_expiry(self) -> None:
        limiter = SlidingWindowRateLimiter(limit=1, window_seconds=1)
        self.assertEqual(limiter.check("learner"), 0)
        self.assertGreater(limiter.check("learner"), 0)
        time.sleep(1.05)
        self.assertEqual(limiter.check("learner"), 0)


class EventBusTests(unittest.TestCase):
    def test_events_are_only_delivered_to_the_matching_user(self) -> None:
        async def verify_user_scope() -> None:
            bus = EventBus()
            learner_queue = bus.subscribe("learner-1")
            other_queue = bus.subscribe("learner-2")
            await bus.publish("learner-1", {"type": "task.created"})
            self.assertEqual(learner_queue.qsize(), 1)
            self.assertEqual(other_queue.qsize(), 0)

        asyncio.run(verify_user_scope())
