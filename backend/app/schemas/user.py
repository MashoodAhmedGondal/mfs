# schemas/user.py
# Pydantic schemas for User
# These define what data comes IN and what data goes OUT

from pydantic import BaseModel
from typing import Optional


# ─────────────────────────────────────────────
# INPUT SCHEMAS (data we RECEIVE from the user)
# ─────────────────────────────────────────────

class UserCreate(BaseModel):
    """Used when registering a new user → POST /users/register"""
    # TODO: Add fields - username, email, password

class UserUpdate(BaseModel):
    """Used when updating a profile → PUT /users/me/profile"""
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

    class Config:
        from_attributes = True


class TokenResponse(BaseModel):
    """Returned after successful login"""
    # TODO: Add fields - access_token, token_type
