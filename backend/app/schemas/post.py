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
    # TODO: Add fields - content, optional group_id

class PostUpdate(BaseModel):
    """Used when editing a post → PUT /posts/{post_id}"""
    # TODO: Add fields - content


# ─────────────────────────────────────────────
# OUTPUT SCHEMAS (data we SEND BACK to client)
# ─────────────────────────────────────────────

class PostResponse(BaseModel):
    """Returned after create, get, update post"""
    # TODO: Add fields - id, content, user_id, group_id, created_at

    class Config:
        from_attributes = True
