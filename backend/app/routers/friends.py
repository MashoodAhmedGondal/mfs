# routers/friends.py
# Takes input from user → calls db function → returns response

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from backend.app.database import get_db
from backend.app.schemas.friend import FriendshipResponse
from backend.app.db import db_friend

router = APIRouter(prefix="/friends", tags=["Friends"])


@router.post("/request/{user_id}", status_code=201) # status_code=201 means "Created"
def send_friend_request(user_id: int, db: Session = Depends(get_db)):
    
    # TODO: Add current_user dependency from auth
    # TODO: Call db_friend.send_friend_request(db, current_user.id, user_id)
    pass


@router.get("/")
def get_friends(db: Session = Depends(get_db)):
    # TODO: Add current_user dependency from auth
    # TODO: Call db_friend.get_all_friends(db, current_user.id)
    pass


@router.get("/pending")
def get_pending_requests(db: Session = Depends(get_db)):
    # TODO: Add current_user dependency from auth
    # TODO: Call db_friend.get_pending_requests(db, current_user.id)
    pass


@router.put("/accept/{request_id}")
def accept_friend_request(request_id: int, db: Session = Depends(get_db)):
    # TODO: Add current_user dependency from auth
    # TODO: Call db_friend.accept_request(db, request_id, current_user.id)
    pass


@router.put("/deny/{request_id}")
def deny_friend_request(request_id: int, db: Session = Depends(get_db)):
    # TODO: Add current_user dependency from auth
    # TODO: Call db_friend.deny_request(db, request_id, current_user.id)
    pass


@router.delete("/{friendship_id}", status_code=204)
def remove_friend(friendship_id: int, db: Session = Depends(get_db)):
    # TODO: Add current_user dependency from auth
    # TODO: Call db_friend.remove_friend(db, friendship_id, current_user.id)
    pass
