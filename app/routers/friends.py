# routers/friends.py
# Friend endpoints - write your logic in the TODO sections

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from models.friend import Friendship
from models.user import User
from schemas.friend import FriendshipResponse
from auth import get_current_user

router = APIRouter(prefix="/friends", tags=["Friends"])


# ─────────────────────────────────────────────
# CREATE - Send a friend request
# ─────────────────────────────────────────────

@router.post("/request/{user_id}", response_model=FriendshipResponse, status_code=201)
def send_friend_request(user_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    # TODO: Check user is not sending request to themselves
    # TODO: Check the other user exists
    # TODO: Check request does not already exist
    # TODO: Create and save the friendship with status "pending"
    # TODO: Return the friendship
    pass


# ─────────────────────────────────────────────
# READ - Get all my friends
# ─────────────────────────────────────────────

@router.get("/", response_model=List[FriendshipResponse])
def get_friends(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    # TODO: Get all friendships where status == "accepted"
    # TODO: Filter where current_user is sender OR receiver
    # TODO: Return list
    pass


# ─────────────────────────────────────────────
# READ - Get pending requests sent TO me
# ─────────────────────────────────────────────

@router.get("/pending", response_model=List[FriendshipResponse])
def get_pending_requests(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    # TODO: Get all friendships where receiver_id == current_user.id
    # TODO: Filter where status == "pending"
    # TODO: Return list
    pass


# ─────────────────────────────────────────────
# UPDATE - Accept a friend request
# ─────────────────────────────────────────────

@router.put("/accept/{request_id}", response_model=FriendshipResponse)
def accept_friend_request(request_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    # TODO: Find the friendship by ID
    # TODO: Check receiver_id == current_user.id (403 if not)
    # TODO: Check status is still "pending"
    # TODO: Set status to "accepted"
    # TODO: Save and return
    pass


# ─────────────────────────────────────────────
# UPDATE - Deny a friend request
# ─────────────────────────────────────────────

@router.put("/deny/{request_id}", response_model=FriendshipResponse)
def deny_friend_request(request_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    # TODO: Find the friendship by ID
    # TODO: Check receiver_id == current_user.id (403 if not)
    # TODO: Set status to "denied"
    # TODO: Save and return
    pass


# ─────────────────────────────────────────────
# DELETE - Remove a friend
# ─────────────────────────────────────────────

@router.delete("/{friendship_id}", status_code=204)
def remove_friend(friendship_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    # TODO: Find the friendship by ID
    # TODO: Check current_user is part of this friendship (403 if not)
    # TODO: Delete the friendship
    pass
