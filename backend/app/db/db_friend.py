# db/db_friend.py
# All database functions for Friendship
# These are called by routers/friends.py

from sqlalchemy.orm import Session
from backend.app.models.friend import Friendship, FriendshipStatus
from backend.app.db import db_user
from fastapi import HTTPException


# ─────────────────────────────────────────────
# CREATE
# ─────────────────────────────────────────────

def send_friend_request(db: Session, sender_id: int, receiver_id: int):
    # Validate self-friendship
    if sender_id == receiver_id:
        raise HTTPException(status_code=400, detail="Cannot send friend request to yourself")
    
    # Check receiver exists
    receiver = db_user.get_user_by_id(db, receiver_id)
    if not receiver:
        raise HTTPException(status_code=404, detail="User not found")
    
    # Check for existing friendship in either direction (bidirectional)
    existing_friendship = Friendship.check_existing_friendship(db, sender_id, receiver_id)
    if existing_friendship:
        raise HTTPException(status_code=400, detail="Friendship already exists or pending")
    
    # Create new friendship request
    new_friendship = Friendship(
        sender_id=sender_id,
        receiver_id=receiver_id,
        status=FriendshipStatus.PENDING
    )
    db.add(new_friendship)
    db.commit()
    db.refresh(new_friendship)
    return new_friendship


# ─────────────────────────────────────────────
# READ
# ─────────────────────────────────────────────

def get_all_friends(db: Session, user_id: int):
    # Get all accepted friendships where user is either sender or receiver (bidirectional)
    friends = db.query(Friendship).filter(
        ((Friendship.sender_id == user_id) | (Friendship.receiver_id == user_id)),
        Friendship.status == FriendshipStatus.ACCEPTED
    ).all()
    return friends


def get_pending_requests(db: Session, user_id: int):
    # Get all pending requests where current user is the receiver
    pending_requests = db.query(Friendship).filter(
        Friendship.receiver_id == user_id,
        Friendship.status == FriendshipStatus.PENDING
    ).all()
    return pending_requests


def get_friend_ids(db: Session, user_id: int):
    # Get all accepted friendships
    friendships = db.query(Friendship).filter(
        ((Friendship.sender_id == user_id) | (Friendship.receiver_id == user_id)),
        Friendship.status == FriendshipStatus.ACCEPTED
    ).all()
    
    # Extract friend IDs from both directions
    friend_ids = []
    for friendship in friendships:
        if friendship.sender_id == user_id:  # type: ignore[comparison-overlap]
            friend_ids.append(friendship.receiver_id)
        else:
            friend_ids.append(friendship.sender_id)
    
    return friend_ids


# ─────────────────────────────────────────────
# UPDATE
# ─────────────────────────────────────────────

def accept_request(db: Session, request_id: int, current_user_id: int):
    # Find friendship by ID
    friendship = db.query(Friendship).filter(Friendship.id == request_id).first()
    if not friendship:
        raise HTTPException(status_code=404, detail="Friend request not found")
    
    # Authorization: Only receiver can accept
    if friendship.receiver_id != current_user_id:  # type: ignore[comparison-overlap]
        raise HTTPException(status_code=403, detail="You are not authorized to accept this request")
    
    # Validate status transition using model method
    if not friendship.can_transition_to(FriendshipStatus.ACCEPTED):
        raise HTTPException(
            status_code=400, 
            detail=f"Cannot accept request with status '{friendship.status.value}'"
        )
    
    # Update status
    friendship.status = FriendshipStatus.ACCEPTED  # type: ignore[assignment]
    db.commit()
    db.refresh(friendship)
    return friendship


def deny_request(db: Session, request_id: int, current_user_id: int):
    # Find friendship by ID
    friendship = db.query(Friendship).filter(Friendship.id == request_id).first()
    if not friendship:
        raise HTTPException(status_code=404, detail="Friend request not found")
    
    # Authorization: Only receiver can deny
    if friendship.receiver_id != current_user_id:  # type: ignore[comparison-overlap]
        raise HTTPException(status_code=403, detail="You are not authorized to deny this request")
    
    # Validate status transition using model method
    if not friendship.can_transition_to(FriendshipStatus.DENIED):
        raise HTTPException(
            status_code=400,
            detail=f"Cannot deny request with status '{friendship.status.value}'"
        )
    
    # Update status
    friendship.status = FriendshipStatus.DENIED  # type: ignore[assignment]
    db.commit()
    db.refresh(friendship)
    return friendship


# ─────────────────────────────────────────────
# DELETE
# ─────────────────────────────────────────────

def remove_friend(db: Session, friendship_id: int, current_user_id: int):
    # TODO: Find friendship by ID → raise 404 if not found
    # TODO: Check current_user_id is sender OR receiver → raise 403 if not
    # TODO: db.delete → db.commit
    pass
