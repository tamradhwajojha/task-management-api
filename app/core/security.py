from typing import Optional

from pwdlib import PasswordHash

from app.core.config import ACCESS_TOKEN_MINUTES, JWT_SECRET

password_hash = PasswordHash.recommended()
ALGORITHM = "HS256"


def hash_password(password: str) -> str:
    # TASK M1.1: Hash the password with password_hash; never store the plain text.
    raise NotImplementedError("Complete M1.1: password hashing")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    # TASK M1.2: Verify a login password against the stored password hash.
    raise NotImplementedError("Complete M1.2: password verification")


def create_access_token(user_id: str) -> str:
    # TASK M1.3: Sign a JWT containing sub=user_id and an exp based on the configured lifetime.
    # Use the configured JWT_SECRET and ALGORITHM; do not accept an algorithm from user input.
    raise NotImplementedError("Complete M1.3: access-token creation")


def verify_access_token(token: str) -> Optional[dict]:
    # TASK M1.4: Decode only with the configured secret and explicit algorithm.
    # Return claims for a valid token and None for an invalid or expired token.
    raise NotImplementedError("Complete M1.4: access-token verification")
