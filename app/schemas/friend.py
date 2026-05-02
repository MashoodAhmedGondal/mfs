# schemas/friend.py
# Pydantic schemas for Friendship
# These define what data comes IN and what data goes OUT

from pydantic import BaseModel
from datetime import datetime


# ─────────────────────────────────────────────
# INPUT SCHEMAS (data we RECEIVE from the user)
# ─────────────────────────────────────────────

# No input body needed for friend requests
# The user_id comes from the URL path → /friends/request/{user_id}


# ─────────────────────────────────────────────
# OUTPUT SCHEMAS (data we SEND BACK to the client)
# ─────────────────────────────────────────────

class FriendshipResponse(BaseModel):
    """Returned after sending, accepting, or denying a friend request"""
    id: int
    sender_id: int
    receiver_id: int
    status: str       # pending, accepted, or denied
    created_at: datetime

    class Config:
        from_attributes = True
