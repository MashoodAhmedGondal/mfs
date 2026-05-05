# schemas/user.py
# Pydantic schemas for User
# These define what data comes IN and what data goes OUT

from pydantic import BaseModel
from typing import Optional # ⚠️ Not required...
from datetime import datetime # ⚠️ Not used...

# ─────────────────────────────────────────────
# INPUT SCHEMAS (data we RECEIVE from the user)
# ─────────────────────────────────────────────

class UserCreate(BaseModel):
    """Used when registering a new user → POST /users/register"""
    username: str
    email: str
    password: str
    bio: Optional[str] = None
    # TODO: Add fields - username, email, password

class UserUpdate(BaseModel):
    """Used when updating a profile → PUT /users/me/profile"""
    username: Optional[str] = None
    usernamenew: str | None = None
    email: Optional[str] = None
    old_password: Optional[str] = None
    new_password: Optional[str] = None
    bio: Optional[str] = None

    # TODO: Add optional fields - username, bio

class UserLogin(BaseModel):
    """Used when logging in → POST /users/login"""
    # TODO: Add fields - email, password


# ─────────────────────────────────────────────
# OUTPUT SCHEMAS (data we SEND BACK to client)
# ─────────────────────────────────────────────

class UserResponse(BaseModel):
    """Returned after register, get profile, update profile"""
    # TODO: Add fields - id, username, email, bio, role
    id : int
    username : str
    email : str
    bio: Optional[str] = None
    role : str

    class Config:
        from_attributes = True


class TokenResponse(BaseModel):
    """Returned after successful login"""
    access_token: str
    token_type: str
    session_started: str
    session_expires: str
    expires_in_minutes: int
# TODO: Add fields - access_token, token_type
