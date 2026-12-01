from fastapi import APIRouter, Depends, HTTPException, status

from app.core.dependencies import get_current_user
from app.schemas import LoginRequest, RegisterRequest, TokenResponse, UserPublic

router = APIRouter(prefix="/api/v1/auth", tags=["authentication"])


@router.post(
    "/register",
    response_model=UserPublic,
    status_code=status.HTTP_201_CREATED,
)
def register(payload: RegisterRequest) -> UserPublic:
    # TASK M5.4: After M5, attach the auth rate-limit dependency to this endpoint.
    # TASK M1.8: Create an account with a hashed password; return 409 for a duplicate email.
    # Return only UserPublic fields. Never include a password or hash in the response.
    raise HTTPException(status_code=501, detail="Complete M1.6: user registration")


@router.post("/token", response_model=TokenResponse)
def login(payload: LoginRequest) -> TokenResponse:
    # TASK M5.4: After M5, attach the auth rate-limit dependency to this endpoint.
    # TASK M1.9: Look up the account, verify its password, and return a signed access token.
    # Return the same 401 message for an unknown email and a wrong password.
    raise HTTPException(status_code=501, detail="Complete M1.7: user login")


@router.get("/me", response_model=UserPublic)
def read_current_user(
    current_user: UserPublic = Depends(get_current_user),
) -> UserPublic:
    # TASK M1.11: Return the current user resolved by get_current_user.
    raise HTTPException(status_code=501, detail="Complete M1.8: current-user endpoint")
