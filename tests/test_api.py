import unittest

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


class StarterSmokeTests(unittest.TestCase):
    def test_health_endpoint_is_ready(self) -> None:
        response = client.get("/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "healthy"})

    def test_unimplemented_auth_route_identifies_its_milestone(self) -> None:
        response = client.post(
            "/api/v1/auth/register",
            json={
                "email": "learner@example.com",
                "password": "correct-horse-battery",
            },
        )
        self.assertEqual(response.status_code, 501)
        self.assertIn("M1.6", response.json()["detail"])

    @unittest.skip("M1.12: implement auth first, then remove this skip.")
    def test_register_login_and_read_current_user(self) -> None:
        # TASK M1.12: Register, log in, then call /api/v1/auth/me with the bearer token.
        self.fail("Implement the M1 authentication flow")

    @unittest.skip("M2.10: implement task creation first, then remove this skip.")
    def test_create_task_returns_default_priority(self) -> None:
        # TASK M2.10: After authentication, create a task and assert priority defaults to 3.
        self.fail("Implement the M2 task creation and priority behavior")
