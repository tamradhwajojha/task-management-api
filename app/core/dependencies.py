from typing import Optional

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from app.schemas import UserPublic

bearer_scheme = HTTPBearer(auto_error=False)


def get_current_user(
    credentials: Optional[HTTPAuthorizationCredentials] = Depends(bearer_scheme),
) -> UserPublic:
    # TASK M1.10: Reject a missing/invalid token with 401 and WWW-Authenticate: Bearer.
    # For a valid token, read its subject, load that user, and return the public user.
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Complete M1.5: authenticated-user dependency",
    )
