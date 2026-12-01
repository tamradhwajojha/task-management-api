import os

from dotenv import load_dotenv

load_dotenv()


def _positive_int(name: str, default: int) -> int:
    value = int(os.getenv(name, str(default)))
    if value < 1:
        raise ValueError("{} must be greater than zero".format(name))
    return value


JWT_SECRET = os.getenv("JWT_SECRET")
if not JWT_SECRET:
    raise RuntimeError("JWT_SECRET must be set; copy .env.example to .env")
if len(JWT_SECRET) < 32:
    raise ValueError("JWT_SECRET must contain at least 32 characters")

WEBHOOK_SECRET = os.getenv("WEBHOOK_SECRET")
if not WEBHOOK_SECRET:
    raise RuntimeError("WEBHOOK_SECRET must be set; copy .env.example to .env")
if len(WEBHOOK_SECRET) < 32:
    raise ValueError("WEBHOOK_SECRET must contain at least 32 characters")

ACCESS_TOKEN_MINUTES = _positive_int("ACCESS_TOKEN_MINUTES", 30)
RATE_LIMIT_REQUESTS = _positive_int("RATE_LIMIT_REQUESTS", 10)
RATE_LIMIT_WINDOW_SECONDS = _positive_int("RATE_LIMIT_WINDOW_SECONDS", 60)
