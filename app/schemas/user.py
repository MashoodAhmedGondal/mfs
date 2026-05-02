# schemas/user.py
# Pydantic schemas for User
# These define what data comes IN and what data goes OUT

from pydantic import BaseModel, EmailStr
from typing import Optional


# ─────────────────────────────────────────────
# INPUT SCHEMAS (data we RECEIVE from the user)
# ─────────────────────────────────────────────

class UserCreate(BaseModel):
    """Used when registering a new user → POST /users/register"""
    username: str
    email: str
    password: str


class UserUpdate(BaseModel):
    """Used when updating a profile → PUT /users/me/profile"""
    username: Optional[str] = None
    bio: Optional[str] = None


class UserLogin(BaseModel):
    """Used when logging in → POST /users/login"""
    email: str
    password: str


# ─────────────────────────────────────────────
# OUTPUT SCHEMAS (data we SEND BACK to the client)
# ─────────────────────────────────────────────

class UserResponse(BaseModel):
    """Returned after register, get profile, update profile"""
    id: int
    username: str
    email: str
    bio: Optional[str]
    role: str

    class Config:
        from_attributes = True  # allows reading from SQLAlchemy models


class TokenResponse(BaseModel):
    """Returned after successful login"""
    access_token: str
    token_type: str
