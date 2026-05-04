# routers/posts.py
# Takes input from user → calls db function → returns response

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from backend.app.database import get_db
from backend.app.schemas.post import PostCreate, PostUpdate
from backend.app.db import db_post, db_friend

router = APIRouter(prefix="/posts", tags=["Posts"])


@router.post("/", status_code=201)
def create_post(post_data: PostCreate, db: Session = Depends(get_db)):
    # TODO: Add current_user dependency from auth
    # TODO: Call db_post.create_post(db, post_data, current_user.id)
    pass


@router.get("/me")
def get_my_wall(db: Session = Depends(get_db)):
    # TODO: Add current_user dependency from auth
    # TODO: Call db_post.get_user_wall(db, current_user.id)
    pass


@router.get("/feed")
def get_friends_feed(db: Session = Depends(get_db)):
    # TODO: Add current_user dependency from auth
    # TODO: Call db_friend.get_friend_ids(db, current_user.id) to get friend IDs
    # TODO: Call db_post.get_friends_feed(db, friend_ids)
    pass


@router.get("/{post_id}")
def get_post(post_id: int, db: Session = Depends(get_db)):
    # TODO: Call db_post.get_post_by_id(db, post_id)
    return db_post.get_post_by_id(db, post_id)


@router.put("/{post_id}")
def update_post(post_id: int, update_data: PostUpdate, db: Session = Depends(get_db)):
    # TODO: Add current_user dependency from auth
    # TODO: Call db_post.update_post(db, post_id, update_data, current_user.id)
    pass


@router.delete("/{post_id}", status_code=204)
def delete_post(post_id: int, db: Session = Depends(get_db)):
    # TODO: Add current_user dependency from auth
    # TODO: Call db_post.delete_post(db, post_id, current_user.id)
    pass

"""

How to use a JWT Auth in other Router

"""

# # routers/posts.py
# from backend.app.auth import get_current_user
#
# @router.post("/")
# def create_post(
#     post_data: PostCreate,
#     db: Session = Depends(get_db),
#     current_user = Depends(get_current_user)  # ← protected!
# ):
#     return db_post.create_post(db, post_data, current_user.id)
