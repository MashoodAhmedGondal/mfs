# routers/friends.py
# Friend endpoints - fill in the logic in the TODO sections

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from backend.app.database import get_db
from backend.app.models.friend import Friendship
from backend.app.schemas.friend import FriendshipResponse

router = APIRouter(prefix="/friends", tags=["Friends"])


# ─────────────────────────────────────────────
# CREATE - Send a friend request
# ─────────────────────────────────────────────

@router.post("/request/{user_id}", status_code=201)
def send_friend_request(user_id: int, db: Session = Depends(get_db)):
    # TODO: Add current_user dependency from auth
    # TODO: Raise 400 if user tries to send request to themselves
    # TODO: Check the other user exists → raise 404 if not
    # TODO: Check if request already exists → raise 400 if it does
    # TODO: Create new Friendship with status "pending"
    # TODO: Save and return friendship
    pass


# ─────────────────────────────────────────────
# READ - Get all my accepted friends
# ─────────────────────────────────────────────

@router.get("/")
def get_friends(db: Session = Depends(get_db)):
    # TODO: Add current_user dependency from auth
    # TODO: Get all friendships where status == "accepted"
    # TODO: Filter where current_user is sender OR receiver
    # TODO: Return list
    pass


# ─────────────────────────────────────────────
# READ - Get pending requests sent TO me
# ─────────────────────────────────────────────

@router.get("/pending")
def get_pending_requests(db: Session = Depends(get_db)):
    # TODO: Add current_user dependency from auth
    # TODO: Get all friendships where receiver_id == current_user.id
    # TODO: Filter where status == "pending"
    # TODO: Return list
    pass


# ─────────────────────────────────────────────
# UPDATE - Accept a friend request
# ─────────────────────────────────────────────

@router.put("/accept/{request_id}")
def accept_friend_request(request_id: int, db: Session = Depends(get_db)):
    # TODO: Add current_user dependency from auth
    # TODO: Find friendship by ID → raise 404 if not found
    # TODO: Check receiver_id == current_user.id → raise 403 if not
    # TODO: Check status is still "pending" → raise 400 if not
    # TODO: Set status to "accepted" and save
    # TODO: Return updated friendship
    pass


# ─────────────────────────────────────────────
# UPDATE - Deny a friend request
# ─────────────────────────────────────────────

@router.put("/deny/{request_id}")
def deny_friend_request(request_id: int, db: Session = Depends(get_db)):
    # TODO: Add current_user dependency from auth
    # TODO: Find friendship by ID → raise 404 if not found
    # TODO: Check receiver_id == current_user.id → raise 403 if not
    # TODO: Set status to "denied" and save
    # TODO: Return updated friendship
    pass


# ─────────────────────────────────────────────
# DELETE - Remove a friend
# ─────────────────────────────────────────────

@router.delete("/{friendship_id}", status_code=204)
def remove_friend(friendship_id: int, db: Session = Depends(get_db)):
    # TODO: Add current_user dependency from auth
    # TODO: Find friendship by ID → raise 404 if not found
    # TODO: Check current_user is part of this friendship → raise 403 if not
    # TODO: Delete friendship from database
    pass
