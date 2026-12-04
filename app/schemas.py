"""Pydantic schemas: validate request bodies and shape API responses."""
from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class UserBase(BaseModel):
    first_name: str = Field(..., min_length=1, max_length=50, examples=["Rahul"])
    last_name: str = Field(..., min_length=1, max_length=50, examples=["Patil"])
    email: EmailStr = Field(..., examples=["rahul.patil@example.com"])
    phone: str | None = Field(None, max_length=20, examples=["9876543210"])
    city: str | None = Field(None, max_length=100, examples=["Pune"])


class UserCreate(UserBase):
    """Body for POST /users/register."""
    password: str = Field(..., min_length=6, max_length=128, examples=["secret123"])


class UserUpdate(BaseModel):
    """Body for PUT /users/{user_id}. Every field is optional."""
    first_name: str | None = Field(None, min_length=1, max_length=50)
    last_name: str | None = Field(None, min_length=1, max_length=50)
    email: EmailStr | None = None
    phone: str | None = Field(None, max_length=20)
    city: str | None = Field(None, max_length=100)
    password: str | None = Field(None, min_length=6, max_length=128)


class UserOut(UserBase):
    """What the API returns. The password is never sent back."""
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime
