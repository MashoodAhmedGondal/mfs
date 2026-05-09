# routers/friends.py
# Takes input from user → calls db function → returns response

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from backend.app.database import get_db
from backend.app.schemas.friend import FriendshipResponse
from backend.app.db import db_friend
from backend.app.auth import get_current_user
from backend.app.models.user import User

router = APIRouter(prefix="/friends", tags=["Friends"])


@router.post("/request/{user_id}", response_model=FriendshipResponse, status_code=201) # status_code=201 means "Created"
def send_friend_request(
    user_id: int, 
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
) -> FriendshipResponse:
    return db_friend.send_friend_request(db, current_user.id, user_id)  # type: ignore[arg-type]


# @router.post("/block/{user_id}", response_model=FriendshipResponse, status_code=201)
# def block_user(
#     user_id: int,
#     db: Session = Depends(get_db),
#     current_user: User = Depends(get_current_user)
# ):
#     """Block a user - creates or updates friendship to BLOCKED status"""
#     return db_friend.block_user(db, current_user.id, user_id)  # type: ignore[arg-type]


@router.get("/", response_model=list[FriendshipResponse])
def get_friends(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
) -> list[FriendshipResponse]:
    return db_friend.get_all_friends(db, current_user.id)  # type: ignore[arg-type]


@router.get("/pending", response_model=list[FriendshipResponse])
def get_pending_requests(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
) -> list[FriendshipResponse]:
    return db_friend.get_pending_requests(db, current_user.id)  # type: ignore[arg-type]


@router.get("/sent", response_model=list[FriendshipResponse])
def get_sent_requests(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
) -> list[FriendshipResponse]:
    """Get all pending friend requests sent by the current user"""
    return db_friend.get_sent_requests(db, current_user.id)  # type: ignore[arg-type]


# @router.get("/blocked", response_model=list[FriendshipResponse])
# def get_blocked_users(
#     db: Session = Depends(get_db),
#     current_user: User = Depends(get_current_user)
# ):
#     """Get all users blocked by the current user"""
#     return db_friend.get_blocked_users(db, current_user.id)  # type: ignore[arg-type]


@router.put("/accept/{request_id}", response_model=FriendshipResponse)
def accept_friend_request(
    request_id: int, 
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
) -> FriendshipResponse:
    return db_friend.accept_request(db, request_id, current_user.id)  # type: ignore[arg-type]


@router.put("/deny/{request_id}", response_model=FriendshipResponse)
def deny_friend_request(
    request_id: int, 
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
) -> FriendshipResponse:
    return db_friend.deny_request(db, request_id, current_user.id)  # type: ignore[arg-type]


# @router.delete("/{friendship_id}", status_code=204)
# def remove_friend(
#     friendship_id: int, 
#     db: Session = Depends(get_db),
#     current_user: User = Depends(get_current_user)
# ):
#     """Remove a friend (unfriend) - deletes the friendship record"""
#     db_friend.remove_friend(db, friendship_id, current_user.id)  # type: ignore[arg-type]
