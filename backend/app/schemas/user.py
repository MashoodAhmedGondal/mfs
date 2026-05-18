# schemas/user.py
# Pydantic schemas for User
# These define what data comes IN and what data goes OUT

from pydantic import BaseModel, ConfigDict, Field, field_validator

MIN_PASSWORD_LENGTH: int = 3

# ─────────────────────────────────────────────
# INPUT SCHEMAS (data we RECEIVE from the user)
# ─────────────────────────────────────────────

class UserCreate(BaseModel):
    """
    Schema for creating a new user account.
    
    Used by: POST /users/register
    """
    username: str = Field(min_length=1, description="Unique username for the account")
    email: str = Field(description="User's email address")
    password: str = Field(min_length=MIN_PASSWORD_LENGTH, description="Password for the account (will be hashed)")
    bio: str | None = Field(None, description="Optional user biography")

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
    """
    Schema for updating user profile information.
    
    Used by: PATCH /users/me/profile
    All fields are optional - only provided fields will be updated.
    """
    username: str | None = Field(None, min_length=1, description="Updated username")
    email: str | None = Field(None, description="Updated email address")
    bio: str | None = Field(None, description="Updated biography")

    @field_validator("username")
    def username_not_empty(cls, v):
        # v could be None since it's optional
        if v is not None and not v.strip():
            raise ValueError("Username cannot be empty")
        return v

class UserPasswordUpdate(BaseModel):
    """
    Schema for updating user password.
    
    Used by: PATCH /users/change/password
    Both fields are required for security verification.
    """
    old_password: str = Field(description="Current password for verification")
    new_password: str = Field(min_length=MIN_PASSWORD_LENGTH, description="New password (minimum 8 characters)")


# class UserLogin(BaseModel): 
#     """Used when logging in → POST /users/login"""
#     # TODO: Add fields - email, password


# ─────────────────────────────────────────────
# OUTPUT SCHEMAS (data we SEND BACK to client)
# ─────────────────────────────────────────────

class UserResponse(BaseModel):
    """
    Schema for user data returned by API.
    
    Used by: POST /users/register, GET /users/me/profile, 
             PATCH /users/me/profile, GET /users/{user_id}, GET /users/all
    """
    model_config = ConfigDict(from_attributes=True)

    id: int = Field(description="Unique user ID")
    username: str = Field(description="Username")
    email: str = Field(description="Email address")
    bio: str | None = Field(None, description="User biography")
    role: str = Field(description="User role (e.g., 'user', 'admin')")


class TokenResponse(BaseModel):
    """
    Schema for JWT token response.
    
    Used by: POST /token
    """
    access_token: str = Field(description="JWT access token")
    token_type: str = Field(description="Token type (always 'bearer')")

class MessageResponse(BaseModel):
    """
    Generic message response schema.
    
    Used by: PATCH /users/change/password and other endpoints returning simple messages.
    """
    message: str = Field(description="Response message")