# db/db_friend.py
# All database functions for Friendship
# These are called by routers/friends.py

from sqlalchemy.orm import Session
from backend.app.models.friend import DBFriendship, FriendshipStatus
from backend.app.db import db_user
from fastapi import HTTPException, status


# ─────────────────────────────────────────────
# CREATE
# ─────────────────────────────────────────────

def send_friend_request(db: Session, sender_id: int, receiver_id: int):
    # Validate self-friendship
    if sender_id == receiver_id:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Cannot send friend request to yourself")
    
    # Check receiver exists
    receiver = db_user.get_user_by_id(db, receiver_id)
    if not receiver:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    
    # Check for existing friendship in either direction (bidirectional)
    existing_friendship = DBFriendship.check_existing_friendship(db, sender_id, receiver_id)
    if existing_friendship:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Friendship already exists or pending")
    
    # Create new friendship request
    new_friendship = DBFriendship(
        sender_id=sender_id,
        receiver_id=receiver_id,
        status=FriendshipStatus.PENDING
    )
    db.add(new_friendship)
    db.commit()
    db.refresh(new_friendship)
    
    return new_friendship


# def block_user(db: Session, blocker_id: int, blocked_id: int):
#     """Block a user - creates or updates friendship to BLOCKED status"""
#     # Validate self-blocking
#     if blocker_id == blocked_id:
#         raise HTTPException(status_code=400, detail="Cannot block yourself")
    
#     # Check blocked user exists
#     blocked_user = db_user.get_user_by_id(db, blocked_id)
#     if not blocked_user:
#         raise HTTPException(status_code=404, detail="User not found")
    
#     # Check for existing friendship in either direction
#     existing_friendship = Friendship.check_existing_friendship(db, blocker_id, blocked_id)
#     if existing_friendship:
#         # Update existing friendship to BLOCKED
#         # Note: can_transition_to prevents transitioning FROM blocked, so this only works if not already blocked
#         if existing_friendship.status == FriendshipStatus.BLOCKED:  # type: ignore[comparison-overlap]
#             raise HTTPException(status_code=400, detail="User is already blocked")
#         existing_friendship.status = FriendshipStatus.BLOCKED  # type: ignore[assignment]
#         db.commit()
#         db.refresh(existing_friendship)
#         return existing_friendship
    
#     # Create new blocked relationship
#     new_block = Friendship(
#         sender_id=blocker_id,
#         receiver_id=blocked_id,
#         status=FriendshipStatus.BLOCKED
#     )
#     db.add(new_block)
#     db.commit()
#     db.refresh(new_block)
#     return new_block


# ─────────────────────────────────────────────
# READ
# ─────────────────────────────────────────────

def get_all_friends(db: Session, user_id: int):
    # Get all accepted friendships where user is either sender or receiver (bidirectional)
    friends = db.query(DBFriendship).filter(
        ((DBFriendship.sender_id == user_id) | (DBFriendship.receiver_id == user_id)),
        DBFriendship.status == FriendshipStatus.ACCEPTED
    ).all()
    return friends


def get_pending_requests(db: Session, user_id: int):
    # Get all pending requests where current user is the receiver
    pending_requests = db.query(DBFriendship).filter(
        DBFriendship.receiver_id == user_id,
        DBFriendship.status == FriendshipStatus.PENDING
    ).all()
    return pending_requests


def get_sent_requests(db: Session, user_id: int):
    """Get all pending friend requests sent by the current user"""
    sent_requests = db.query(DBFriendship).filter(
        DBFriendship.sender_id == user_id,
        (DBFriendship.status == FriendshipStatus.PENDING) | (DBFriendship.status == FriendshipStatus.DENIED)
    ).all()
    return sent_requests


# def get_blocked_users(db: Session, user_id: int):
#     """Get all users blocked by the current user"""
#     blocked = db.query(Friendship).filter(
#         Friendship.sender_id == user_id,
#         Friendship.status == FriendshipStatus.BLOCKED
#     ).all()
#     return blocked


def get_friend_ids(db: Session, user_id: int):
    # Get all accepted friendships
    friendships = db.query(DBFriendship).filter(
        ((DBFriendship.sender_id == user_id) | (DBFriendship.receiver_id == user_id)),
        DBFriendship.status == FriendshipStatus.ACCEPTED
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
    friendship = db.query(DBFriendship).filter(DBFriendship.id == request_id).first()
    if not friendship:
        raise HTTPException(status_code=404, detail="Friend request not found")
    
    # Authorization: Only receiver can accept
    if friendship.receiver_id != current_user_id:  # type: ignore[comparison-overlap]
        raise HTTPException(status_code=403, detail="You are not authorized to accept this request")
    
    # # Validate status transition using model method
    # if not friendship.can_transition_to(FriendshipStatus.ACCEPTED):
    #     raise HTTPException(
    #         status_code=400, 
    #         detail=f"Cannot accept request with status '{friendship.status.value}'"
    #     )
    
    # Update status
    friendship.status = FriendshipStatus.ACCEPTED  # type: ignore[assignment]
    db.commit()
    db.refresh(friendship)
    return friendship


def deny_request(db: Session, request_id: int, current_user_id: int):
    # Find friendship by ID
    friendship = db.query(DBFriendship).filter(DBFriendship.id == request_id).first()
    if not friendship:
        raise HTTPException(status_code=404, detail="Friend request not found")
    
    # Authorization: Only receiver can deny
    if friendship.receiver_id != current_user_id:  # type: ignore[comparison-overlap]
        raise HTTPException(status_code=403, detail="You are not authorized to deny this request")
    
    # # Validate status transition using model method
    # if not friendship.can_transition_to(FriendshipStatus.DENIED):
    #     raise HTTPException(
    #         status_code=400,
    #         detail=f"Cannot deny request with status '{friendship.status.value}'"
    #     )
    
    # Update status
    friendship.status = FriendshipStatus.DENIED  # type: ignore[assignment]
    db.commit()
    db.refresh(friendship)
    return friendship


# ─────────────────────────────────────────────
# DELETE
# ─────────────────────────────────────────────

def remove_friend(db: Session, friend_id: int, current_user_id: int):
    """Remove a friend (unfriend) - deletes the friendship record"""
    friendship = db.query(DBFriendship).filter(
        (
                (DBFriendship.sender_id == current_user_id) &
                (DBFriendship.receiver_id == friend_id)
        ) |
        (
                (DBFriendship.sender_id == friend_id) &
                (DBFriendship.receiver_id == current_user_id)
        )
    ).first()

    if not friendship:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Friendship not found")

    # Only allow removing ACCEPTED friendships (not pending requests or blocks)
    if not friendship.is_accepted():
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=f"Can only remove accepted friendships, not '{friendship.status.value}' relationships")

    # Delete the friendship
    db.delete(friendship)
    db.commit()
    return



    # # Find friendship by ID
    # friendship = db.query(Friendship).filter(Friendship.id == friendship_id).first()
    # if not friendship:
    #     raise HTTPException(status_code=404, detail="Friendship not found")
    #
    # # Authorization: Check current_user is either sender or receiver
    # if friendship.sender_id != current_user_id and friendship.receiver_id != current_user_id:  # type: ignore[comparison-overlap]
    #     raise HTTPException(status_code=403, detail="You are not authorized to remove this friendship")
    #
    # # Only allow removing ACCEPTED friendships (not pending requests or blocks)
    # if friendship.status != FriendshipStatus.ACCEPTED:  # type: ignore[comparison-overlap]
    #     raise HTTPException(
    #         status_code=400,
    #         detail=f"Can only remove accepted friendships, not '{friendship.status.value}' relationships"
    #     )
    #
    # # Delete the friendship
    # db.delete(friendship)
    # db.commit()
    # return {"message": "Friendship removed successfully"}
