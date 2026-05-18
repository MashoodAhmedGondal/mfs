# schemas/friend.py
# Pydantic schemas for Friendship
# These define what data goes OUT (no input body needed - user_id comes from URL)

from pydantic import BaseModel, ConfigDict
from datetime import datetime


# ─────────────────────────────────────────────
# OUTPUT SCHEMAS (data we SEND BACK to client)
# ─────────────────────────────────────────────

class FriendshipResponse(BaseModel):
    """Returned after sending, accepting, or denying a friend request"""
    model_config = ConfigDict(from_attributes=True)

    id: int
    sender_id: int
    receiver_id: int
    status: str
    created_at: datetime
    updated_at: datetime
