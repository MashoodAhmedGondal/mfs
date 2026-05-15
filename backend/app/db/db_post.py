# db/db_post.py
# All database functions for Post
# These are called by routers/posts.py
from datetime import datetime
from sqlalchemy.exc import IntegrityError
from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from backend.app.models.post import DBPost
from backend.app.models.user import DBUser
from backend.app.schemas.post import PostCreate, PostUpdate

# ─────────────────────────────────────────────
# CREATE
# ─────────────────────────────────────────────

def create_post(db: Session, request: PostCreate, user_id: int):
    new_post = DBPost(
        content=request.content,
        created_at=datetime.utcnow(),
        user_id=user_id,
        group_id= request.group_id
    )
    db.add(new_post)
    try:
        db.commit()
        db.refresh(new_post)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Group does not exist"
        )
    return new_post


# ─────────────────────────────────────────────
# READ
# ─────────────────────────────────────────────

def get_post_by_id(db: Session, post_id: int):
    post = db.query(DBPost).filter(DBPost.id == post_id).first()

    if not post:
        raise HTTPException(status_code=404, detail="Post not found")

    return post



def get_user_wall(db: Session, user_id: int):
    user = db.query(DBUser).filter(DBUser.id == user_id).first()
    return user.posts

    #return db.query(Post).filter(Post.user_id == user_id).order_by(Post.created_at).all()


def get_friends_feed(db: Session, friend_ids: list):
    return db.query(DBPost).filter(DBPost.user_id.in_(friend_ids)).order_by(DBPost.created_at).all()


def get_posts_by_user_id(db, user_id):
    return db.query(DBPost).filter(DBPost.user_id == user_id).order_by(DBPost.created_at).all()

# ─────────────────────────────────────────────
# UPDATE
# ─────────────────────────────────────────────

def update_post(db: Session, post_id: int, request: PostUpdate, current_user_id: int):
    post = db.query(DBPost).filter(DBPost.id == post_id).first()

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
    post = db.query(DBPost).filter(DBPost.id == post_id).first()

    if not post:
        raise HTTPException(status_code=404, detail="Post not found")

    if post.user_id != current_user_id:
        raise HTTPException(status_code=403, detail="Not authorized")

    db.delete(post)
    db.commit()
    return

