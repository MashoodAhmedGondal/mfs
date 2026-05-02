# routers/messages.py
# Message endpoints - write your logic in the TODO sections

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from models.group import Message
from models.user import User
from schemas.group import MessageCreate, MessageResponse
from auth import get_current_user

router = APIRouter(prefix="/messages", tags=["Messages"])


# ─────────────────────────────────────────────
# CREATE - Send a message
# ─────────────────────────────────────────────

@router.post("/{receiver_id}", response_model=MessageResponse, status_code=201)
def send_message(receiver_id: int, message_data: MessageCreate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    # TODO: Check receiver exists
    # TODO: Check current_user and receiver are friends
    # TODO: Create message with sender_id = current_user.id
    # TODO: Save and return message
    pass


# ─────────────────────────────────────────────
# READ - Get conversation with a friend
# ─────────────────────────────────────────────

@router.get("/{friend_id}", response_model=List[MessageResponse])
def get_conversation(friend_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    # TODO: Check they are friends
    # TODO: Get all messages between current_user and friend (both directions)
    # TODO: Order by oldest first (like a real chat)
    # TODO: Return list
    pass


# ─────────────────────────────────────────────
# DELETE - Delete a message
# ─────────────────────────────────────────────

@router.delete("/{message_id}", status_code=204)
def delete_message(message_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    # TODO: Find message by ID
    # TODO: Check sender_id == current_user.id (403 if not)
    # TODO: Delete message
    pass
