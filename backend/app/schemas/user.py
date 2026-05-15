# schemas/user.py
# Pydantic schemas for User
# These define what data comes IN and what data goes OUT

from pydantic import BaseModel, ConfigDict, field_validator
from typing import Optional # ⚠️ Not required...
# from datetime import datetime # ⚠️ Not used...

# ─────────────────────────────────────────────
# INPUT SCHEMAS (data we RECEIVE from the user)
# ─────────────────────────────────────────────

class UserCreate(BaseModel):
    """Used when registering a new user → POST /users/register"""
    username: str
    email: str
    password: str
    bio: Optional[str] = None

    # # Validate username — no empty strings
    # @field_validator("username")
    # def username_not_empty(cls, v):
    #     if not v.strip():
    #         raise ValueError("Username cannot be empty")
    #     return v
    #
    # # Validate password — minimum length
    # @field_validator("password")
    # def password_min_length(cls, v):
    #     if len(v) < 8:
    #         raise ValueError("Password must be at least 8 characters")
    #     return v
    #
    # # Validate email — must have @
    # @field_validator("email")
    # def email_must_have_at(cls, v):
    #     if "@" not in v:
    #         raise ValueError("Invalid email address")
    #     return v
    #
class UserUpdate(BaseModel):
    """Used when updating a profile → PUT /users/me/profile"""
    username: Optional[str] = None
    email: Optional[str] = None
    bio: Optional[str] = None

    @field_validator("username")
    def username_not_empty(cls, v):
        # v could be None since it's optional
        if v is not None and not v.strip():
            raise ValueError("Username cannot be empty")
        return v

class UserPasswordUpdate(BaseModel):
     """Used to Update Password only"""
     old_password: Optional[str] = None
     new_password: Optional[str] = None

     # # Validate password — minimum length
     # @field_validator("password")
     # def new_password_min_length(cls, v):
     #     if len(v) < 8:
     #         raise ValueError("Password must be at least 8 characters")
     #     return v


# class UserLogin(BaseModel): 
#     """Used when logging in → POST /users/login"""
#     # TODO: Add fields - email, password


# ─────────────────────────────────────────────
# OUTPUT SCHEMAS (data we SEND BACK to client)
# ─────────────────────────────────────────────

class UserResponse(BaseModel):
    """Returned after register, get profile, update profile"""
    model_config = ConfigDict(from_attributes=True)

    id : int
    username : str
    email : str
    bio: Optional[str] = None
    role : str


class TokenResponse(BaseModel):
    """Returned after successful login"""
    access_token: str
    token_type: str

class MessageResponse(BaseModel):
    message: str