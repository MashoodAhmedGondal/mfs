# schemas/user.py
# Pydantic schemas for User
# These define what data comes IN and what data goes OUT

import re
from pydantic import BaseModel,field_validator, EmailStr
from typing import Optional # ⚠️ Not required...
# from datetime import datetime # ⚠️ Not used...

# ─────────────────────────────────────────────
# INPUT SCHEMAS (data we RECEIVE from the user)
# ─────────────────────────────────────────────

class UserCreate(BaseModel):
    """Used when registering a new user → POST /users/register"""
    username: str
    email: EmailStr
    password: str
    bio: Optional[str] = None

    # @field_validator("username")
    # def username_valid(cls, v):
    #     if len(v) < 3:
    #         raise ValueError("Username must be at least 3 characters")
    #     if len(v) > 20:
    #         raise ValueError("Username must be less than 20 characters")
    #     if not v.isalnum():
    #         raise ValueError("Username must only contain letters and numbers")
    #     return v
    #
    # @field_validator("password")
    # def password_valid(cls, v):
    #     if len(v) < 8:
    #         raise ValueError("Password must be at least 8 characters")
    #     if not re.search(r"[A-Z]", v):
    #         raise ValueError("Password must contain at least one uppercase letter")
    #     if not re.search(r"[0-9]", v):
    #         raise ValueError("Password must contain at least one number")
    #     return v
    #
    # @field_validator("bio")
    # def bio_valid(cls, v):
    #     if v and len(v) > 200:
    #         raise ValueError("Bio must be less than 200 characters")
    #     return v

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

class MessageResponse(BaseModel):
    message: str