# schemas/group.py
# Pydantic schemas for Group, GroupMember and Message

from pydantic import BaseModel, ConfigDict, field_serializer
from typing import Optional
from datetime import datetime


# ─────────────────────────────────────────────
# GROUP SCHEMAS
# ─────────────────────────────────────────────

class GroupCreate(BaseModel):
    """Used when creating a new group → POST /groups/"""
    name: str
    description : Optional[str] = None

class GroupUpdate(BaseModel):
    """Used when updating a group → PUT /groups/{group_id}"""
    name: str
    description : Optional[str] = None

class GroupResponse(BaseModel):
    """Returned after create or get group"""
    model_config = ConfigDict(from_attributes=True)

    id : int
    name : str
    description : str
    admin_id : int
    created_at: datetime

    @field_serializer("created_at")
    def format_created_at(self, v: datetime) -> str:
        return v.strftime("%B %d, %Y %I:%M %p")  # May 11, 2026 07:11 PM


# ─────────────────────────────────────────────
# GROUP MEMBER SCHEMAS
# ─────────────────────────────────────────────

class GroupMemberResponse(BaseModel):
    """Returned when getting group members"""
    model_config = ConfigDict(from_attributes=True)

    # TODO: Add fields - id, group_id, user_id, joined_at


# ─────────────────────────────────────────────
# MESSAGE SCHEMAS
# ─────────────────────────────────────────────

class MessageCreate(BaseModel):
    """Used when sending a message → POST /messages/{receiver_id}"""
    # TODO: Add fields - content

class MessageResponse(BaseModel):
    """Returned after sending or getting messages"""
    model_config = ConfigDict(from_attributes=True)

    # TODO: Add fields - id, content, sender_id, receiver_id, sent_at
