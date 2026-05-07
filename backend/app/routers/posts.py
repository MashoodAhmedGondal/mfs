# routers/posts.py
# Takes input from user → calls db function → returns response
from os.path import exists

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from backend.app.auth import get_current_user
from backend.app.database import get_db
from backend.app.schemas.post import PostCreate, PostUpdate, PostResponse
from backend.app.db import db_post, db_friend
from backend.app.models.user import User
from typing import List

router = APIRouter(prefix="/posts", tags=["Posts"])


@router.post("/", response_model=PostResponse, status_code=201, summary="Create a new post")
def create_post(post_data: PostCreate, db: Session = Depends(get_db),current_user: User = Depends(get_current_user)):
    return db_post.create_post(db, post_data,current_user.id)


@router.get("/my_wall", response_model=List[PostResponse], summary="Get all posts of current user, without group posts")
def get_my_wall(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return db_post.get_user_wall(db, current_user.id)

@router.get("/feed", response_model=List[PostResponse], description="That will implement after friend relations done")
def get_friends_feed(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    friends_ids = db_friend.get_friend_ids(db, current_user.id)
    return db_post.get_friends_feed(db, friends_ids)


@router.get("/their_wall/{user_id}", response_model=List[PostResponse], description="Get another user's posts")
def get_a_user_posts(user_id: int, db: Session = Depends(get_db)):
    return db_post.get_posts_by_user_id(db, user_id)



@router.get("/{post_id}", response_model=PostResponse, summary="Get a specific post")
def get_post(post_id: int, db: Session = Depends(get_db)):
    return db_post.get_post_by_id(db, post_id)


# @router.put("/update/{post_id}", response_model=PostResponse,summary="Update one of my posts", description="Permanently Update the post")
# def update_post(post_id: int, update_data: PostUpdate, db: Session = Depends(get_db),current_user: User = Depends(get_current_user)):
#     return db_post.update_post(db, post_id, update_data, current_user.id)


# @router.delete("/del/{post_id}", status_code=204, summary="Delete my post",description="Permanently delete the post")
# def delete_post(post_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
#     return db_post.delete_post(db, post_id, current_user.id)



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
