# schemas/group.py
# Pydantic schemas for Group, GroupMember and Message
# These define what data comes IN and what data goes OUT

from pydantic import BaseModel
from typing import Optional
from datetime import datetime


# ─────────────────────────────────────────────
# GROUP SCHEMAS
# ─────────────────────────────────────────────

class GroupCreate(BaseModel):
    """Used when creating a new group → POST /groups/"""
    name: str
    description: Optional[str] = None


class GroupUpdate(BaseModel):
    """Used when updating a group → PUT /groups/{group_id}"""
    name: Optional[str] = None
    description: Optional[str] = None


class GroupResponse(BaseModel):
    """Returned after create or get group"""
    id: int
    name: str
    description: Optional[str]
    admin_id: int
    created_at: datetime

    class Config:
        from_attributes = True


# ─────────────────────────────────────────────
# GROUP MEMBER SCHEMAS
# ─────────────────────────────────────────────

class GroupMemberResponse(BaseModel):
    """Returned when getting group members"""
    id: int
    group_id: int
    user_id: int
    joined_at: datetime

    class Config:
        from_attributes = True


# ─────────────────────────────────────────────
# MESSAGE SCHEMAS
# ─────────────────────────────────────────────

class MessageCreate(BaseModel):
    """Used when sending a message → POST /messages/{receiver_id}"""
    content: str


class MessageResponse(BaseModel):
    """Returned after sending or getting messages"""
    id: int
    content: str
    sender_id: int
    receiver_id: int
    sent_at: datetime

    class Config:
        from_attributes = True
