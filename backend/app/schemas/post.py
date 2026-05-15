# schemas/post.py
# Pydantic schemas for Post
# These define what data comes IN and what data goes OUT

from pydantic import BaseModel, ConfigDict, Field, field_validator
from datetime import datetime


# ─────────────────────────────────────────────
# INPUT SCHEMAS (data we RECEIVE from the user)
# ─────────────────────────────────────────────

class PostCreate(BaseModel):
    """Used when creating a new post → POST /posts/"""
    model_config = ConfigDict(from_attributes=True)

    content: str
    group_id: int | None = None

    @field_validator("content")
    def content_not_empty(cls, v):
        if not v.strip():
            raise ValueError("Content cannot be empty")
        return v





class PostUpdate(BaseModel):
    """Used when editing a post → PUT /posts/{post_id}"""
    content: str

    @field_validator("content")
    def content_not_empty(cls, v):
        if not v.strip():
            raise ValueError("Content cannot be empty")
        return v



# ─────────────────────────────────────────────
# OUTPUT SCHEMAS (data we SEND BACK to client)
# ─────────────────────────────────────────────

class PostResponse(BaseModel):
    """Returned after create, get, update post"""
    model_config = ConfigDict(from_attributes=True)

    id: int
    content: str
    created_at: datetime
    user_id: int
    group_id: int | None = None
