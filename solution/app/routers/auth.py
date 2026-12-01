from fastapi import APIRouter, Depends, HTTPException, status

from app.core.dependencies import get_current_user
from app.core.security import create_access_token, verify_password
from app.schemas import LoginRequest, RegisterRequest, TokenResponse, UserPublic
from app.services.rate_limit import limit_auth_requests
from app.store import create_user, get_user_by_email

router = APIRouter(prefix="/api/v1/auth", tags=["authentication"])


@router.post(
    "/register",
    response_model=UserPublic,
    status_code=status.HTTP_201_CREATED,
    dependencies=[Depends(limit_auth_requests)],
)
def register(payload: RegisterRequest) -> UserPublic:
    user = create_user(payload.email, payload.password)
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="An account with this email already exists",
        )
    return user


@router.post(
    "/token",
    response_model=TokenResponse,
    dependencies=[Depends(limit_auth_requests)],
)
def login(payload: LoginRequest) -> TokenResponse:
    user = get_user_by_email(payload.email)
    if user is None or not verify_password(
        payload.password, user["hashed_password"]
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return TokenResponse(access_token=create_access_token(user["id"]))


@router.get("/me", response_model=UserPublic)
def read_current_user(
    current_user: UserPublic = Depends(get_current_user),
) -> UserPublic:
    return current_user
