# schemas/post.py
# Pydantic schemas for Post
# These define what data comes IN and what data goes OUT

from pydantic import BaseModel
from typing import Optional
from datetime import datetime


# ─────────────────────────────────────────────
# INPUT SCHEMAS (data we RECEIVE from the user)
# ─────────────────────────────────────────────

class PostCreate(BaseModel):
    """Used when creating a new post → POST /posts/"""
    content: str
    group_id: Optional[int] = None  # optional - only if posting in a group


class PostUpdate(BaseModel):
    """Used when editing a post → PUT /posts/{post_id}"""
    content: str


# ─────────────────────────────────────────────
# OUTPUT SCHEMAS (data we SEND BACK to the client)
# ─────────────────────────────────────────────

class PostResponse(BaseModel):
    """Returned after create, get, update post"""
    id: int
    content: str
    user_id: int
    group_id: Optional[int]
    created_at: datetime

    class Config:
        from_attributes = True
