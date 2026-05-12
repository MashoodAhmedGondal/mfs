# schemas/group.py
# Pydantic schemas for Group, GroupMember and Message

from pydantic import BaseModel,field_serializer
from typing import Optional
from datetime import datetime
from typing import List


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
    id : int
    name : str
    description : str
    admin_id : int
    created_at: datetime

    @field_serializer("created_at")
    def format_created_at(self, v: datetime) -> str:
        return v.strftime("%B %d, %Y %I:%M %p")  # May 11, 2026 07:11 PM


    class Config:
        from_attributes = True


# ─────────────────────────────────────────────
# GROUP MEMBER SCHEMAS
# ─────────────────────────────────────────────

class GroupMemberResponse(BaseModel):
    """Returned when getting group members"""
    group_name: str
    total_members: int
    # members: List[MemberDisplay]
    # TODO: Add fields - id, group_id, user_id, joined_at

    class Config:
        from_attributes = True

class JoinGroupMember(BaseModel):
    """Returned when join a group"""
    group_name: str
    joined_at : datetime
    message: str = "Successfully joined the group"

    @field_serializer("joined_at")
    def format_created_at(self, v: datetime) -> str:
        return v.strftime("%B %d, %Y %I:%M %p")  # May 11, 2026 07:11 PM

    class Config:
        from_attributes = True



# ─────────────────────────────────────────────
# MESSAGE SCHEMAS
# ─────────────────────────────────────────────

class MessageCreate(BaseModel):
    """Used when sending a message → POST /messages/{receiver_id}"""
    # TODO: Add fields - content

class MessageResponse(BaseModel):
    """Returned after sending or getting messages"""
    # TODO: Add fields - id, content, sender_id, receiver_id, sent_at

    class Config:
        from_attributes = True
