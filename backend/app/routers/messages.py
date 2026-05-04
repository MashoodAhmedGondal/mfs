# routers/messages.py
# Message endpoints - fill in the logic in the TODO sections

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from backend.app.database import get_db
from backend.app.models.group import Message
from backend.app.schemas.group import MessageCreate, MessageResponse

router = APIRouter(prefix="/messages", tags=["Messages"])


# ─────────────────────────────────────────────
# CREATE - Send a message to a friend
# ─────────────────────────────────────────────

@router.post("/{receiver_id}", status_code=201)
def send_message(receiver_id: int, message_data: MessageCreate, db: Session = Depends(get_db)):
    # TODO: Add current_user dependency from auth
    # TODO: Check receiver exists → raise 404 if not
    # TODO: Check current_user and receiver are friends → raise 403 if not
    # TODO: Create Message with sender_id = current_user.id
    # TODO: Save and return message
    pass


# ─────────────────────────────────────────────
# READ - Get full conversation with a friend
# ─────────────────────────────────────────────

@router.get("/{friend_id}")
def get_conversation(friend_id: int, db: Session = Depends(get_db)):
    # TODO: Add current_user dependency from auth
    # TODO: Check they are friends → raise 403 if not
    # TODO: Get all messages between current_user and friend (both directions)
    # TODO: Order by oldest first (sent_at ascending) like a real chat
    # TODO: Return list of messages
    pass


# ─────────────────────────────────────────────
# DELETE - Delete a message you sent
# ─────────────────────────────────────────────

@router.delete("/{message_id}", status_code=204)
def delete_message(message_id: int, db: Session = Depends(get_db)):
    # TODO: Add current_user dependency from auth
    # TODO: Find message by ID → raise 404 if not found
    # TODO: Check sender_id == current_user.id → raise 403 if not
    # TODO: Delete the message
    pass
