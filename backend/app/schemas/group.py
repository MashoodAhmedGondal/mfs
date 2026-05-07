# # schemas/group.py
# # Pydantic schemas for Group, GroupMember and Message

# from pydantic import BaseModel
# from typing import Optional
# from datetime import datetime


# # ─────────────────────────────────────────────
# # GROUP SCHEMAS
# # ─────────────────────────────────────────────

# class GroupCreate(BaseModel):
#     """Used when creating a new group → POST /groups/"""
#     # TODO: Add fields - name, optional description

# class GroupUpdate(BaseModel):
#     """Used when updating a group → PUT /groups/{group_id}"""
#     # TODO: Add optional fields - name, description

# class GroupResponse(BaseModel):
#     """Returned after create or get group"""
#     # TODO: Add fields - id, name, description, admin_id, created_at

#     class Config:
#         from_attributes = True


# # ─────────────────────────────────────────────
# # GROUP MEMBER SCHEMAS
# # ─────────────────────────────────────────────

# class GroupMemberResponse(BaseModel):
#     """Returned when getting group members"""
#     # TODO: Add fields - id, group_id, user_id, joined_at

#     class Config:
#         from_attributes = True


# # ─────────────────────────────────────────────
# # MESSAGE SCHEMAS
# # ─────────────────────────────────────────────

# class MessageCreate(BaseModel):
#     """Used when sending a message → POST /messages/{receiver_id}"""
#     # TODO: Add fields - content

# class MessageResponse(BaseModel):
#     """Returned after sending or getting messages"""
#     # TODO: Add fields - id, content, sender_id, receiver_id, sent_at

#     class Config:
#         from_attributes = True
