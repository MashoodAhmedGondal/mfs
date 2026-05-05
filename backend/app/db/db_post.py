# db/db_post.py
# All database functions for Post
# These are called by routers/posts.py
from datetime import datetime

from fastapi import HTTPException
from sqlalchemy.orm import Session
from backend.app.models.post import Post
from backend.app.models.user import User
from backend.app.schemas.post import PostCreate, PostUpdate

# ─────────────────────────────────────────────
# CREATE
# ─────────────────────────────────────────────

def create_post(db: Session, request: PostCreate, user_id: int, group_id: int | None = None):
    new_post = Post(
        content=request.content,
        created_at=datetime.utcnow(),
        user_id=user_id,
        group_id=group_id
    )
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return new_post


# ─────────────────────────────────────────────
# READ
# ─────────────────────────────────────────────

def get_post_by_id(db: Session, post_id: int):
    post = db.query(Post).filter(Post.id == post_id).first()

    if not post:
        raise HTTPException(status_code=404, detail="Post not found")

    return post



def get_user_wall(db: Session, user_id: int):
    # TODO: Get all posts where user_id == user_id and ->> group_id == None  <<-
    l = db.query(Post).filter(Post.user_id == user_id).order_by(Post.created_at).all()
    print(user_id, l)
    return l


def get_friends_feed(db: Session, friend_ids: list):
    # TODO: Get all posts where user_id is in friend_ids and group_id == None
    # TODO: Order by created_at descending (newest first)
    # TODO: return list of posts
    pass

def get_posts_by_user_id(db, user_id):
    return db.query(Post).filter(Post.user_id == user_id).order_by(Post.created_at).all()

# ─────────────────────────────────────────────
# UPDATE
# ─────────────────────────────────────────────

def update_post(db: Session, post_id: int, request: PostUpdate, current_user_id: int):
    post = db.query(Post).filter(Post.id == post_id).first()

    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    if post.user_id != current_user_id:
        raise HTTPException(status_code=403, detail="You are not allowed to update this post")

    if not request.content:
        raise HTTPException(status_code=400, detail="Content not provided")

    post.content = request.content
    db.commit()
    db.refresh(post)
    return post


# ─────────────────────────────────────────────
# DELETE
# ─────────────────────────────────────────────

def delete_post(db: Session, post_id: int, current_user_id: int):
    post = db.query(Post).filter(Post.id == post_id).first()

    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    if post.user_id != current_user_id:
        raise HTTPException(status_code=403, detail="You are not allowed to update this post")

    db.delete(post)
    db.commit()
    return {"message": "The post deleted successfully"}

