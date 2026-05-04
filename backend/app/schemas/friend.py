# schemas/friend.py
# Pydantic schemas for Friendship
# These define what data goes OUT (no input body needed - user_id comes from URL)

from pydantic import BaseModel
from datetime import datetime


# ─────────────────────────────────────────────
# OUTPUT SCHEMAS (data we SEND BACK to client)
# ─────────────────────────────────────────────

class FriendshipResponse(BaseModel):
    """Returned after sending, accepting, or denying a friend request"""
    # TODO: Add fields - id, sender_id, receiver_id, status, created_at

    class Config:
        from_attributes = True
