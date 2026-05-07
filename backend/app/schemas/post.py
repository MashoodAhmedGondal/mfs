# schemas/post.py
# Pydantic schemas for Post
# These define what data comes IN and what data goes OUT

from pydantic import BaseModel, Field, field_validator
from datetime import datetime


# ─────────────────────────────────────────────
# INPUT SCHEMAS (data we RECEIVE from the user)
# ─────────────────────────────────────────────

class PostCreate(BaseModel):
    """Used when creating a new post → POST /posts/"""
    content: str
    # group_id: int | None = None

    @field_validator("content")
    def content_not_empty(cls, v):
        if not v.strip():
            raise ValueError("Content cannot be empty")
        return v

    class Config:
        from_attributes = True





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
    id: int
    content: str
    created_at: datetime
    user_id: int
    # group_id: int | None = None

    class Config:
        from_attributes = True
