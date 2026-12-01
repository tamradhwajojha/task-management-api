from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel, EmailStr, Field


class RegisterRequest(BaseModel):
    # M1 starting point: email/password validation is provided.
    email: EmailStr
    password: str = Field(min_length=12, max_length=128)


class LoginRequest(BaseModel):
    email: EmailStr
    password: str = Field(min_length=1, max_length=128)


class UserPublic(BaseModel):
    id: str
    email: EmailStr


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


class TaskCreate(BaseModel):
    # TASK M2.1: Add a priority field with a default and a valid range (for example 1-5).
    title: str = Field(min_length=1, max_length=160)
    description: Optional[str] = Field(default=None, max_length=2000)


class TaskUpdate(BaseModel):
    # TASK M2.1: Add priority here too so callers can update it.
    title: Optional[str] = Field(default=None, min_length=1, max_length=160)
    description: Optional[str] = Field(default=None, max_length=2000)
    completed: Optional[bool] = None


class TaskPublic(BaseModel):
    # TASK M2.1: Include priority so task responses expose the stored value.
    id: str
    title: str
    description: Optional[str]
    completed: bool
    owner_id: str
    created_at: datetime


class TaskPage(BaseModel):
    items: List[TaskPublic]
    total: int
    limit: int
    offset: int


class JobAccepted(BaseModel):
    id: str
    status: str


class JobPublic(JobAccepted):
    result: Optional[str] = None


class WebhookPayload(BaseModel):
    event_id: str = Field(min_length=1)
    event_type: str = Field(min_length=1)
    data: dict
