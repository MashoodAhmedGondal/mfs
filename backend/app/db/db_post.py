# db/db_post.py
# All database functions for Post
# These are called by routers/posts.py

from sqlalchemy.orm import Session
from backend.app.models.post import Post
from backend.app.schemas.post import PostCreate, PostUpdate


# ─────────────────────────────────────────────
# CREATE
# ─────────────────────────────────────────────

def create_post(db: Session, request: PostCreate, user_id: int):
    # TODO: Create new Post object with user_id and content
    # TODO: db.add(new_post)
    # TODO: db.commit()
    # TODO: db.refresh(new_post)
    # TODO: return new_post
    pass


# ─────────────────────────────────────────────
# READ
# ─────────────────────────────────────────────

def get_post_by_id(db: Session, post_id: int):
    # TODO: db.query(Post).filter(Post.id == post_id).first()
    # TODO: raise 404 if not found
    # TODO: return post
    pass


def get_user_wall(db: Session, user_id: int):
    # TODO: Get all posts where user_id == user_id and group_id == None
    # TODO: Order by created_at descending (newest first)
    # TODO: return list of posts
    pass


def get_friends_feed(db: Session, friend_ids: list):
    # TODO: Get all posts where user_id is in friend_ids and group_id == None
    # TODO: Order by created_at descending (newest first)
    # TODO: return list of posts
    pass


# ─────────────────────────────────────────────
# UPDATE
# ─────────────────────────────────────────────

def update_post(db: Session, post_id: int, request: PostUpdate, current_user_id: int):
    # TODO: Find post by ID → raise 404 if not found
    # TODO: Check post.user_id == current_user_id → raise 403 if not
    # TODO: Update content
    # TODO: db.commit()
    # TODO: db.refresh(post)
    # TODO: return updated post
    pass


# ─────────────────────────────────────────────
# DELETE
# ─────────────────────────────────────────────

def delete_post(db: Session, post_id: int, current_user_id: int):
    # TODO: Find post by ID → raise 404 if not found
    # TODO: Check post.user_id == current_user_id → raise 403 if not
    # TODO: db.delete(post)
    # TODO: db.commit()
    pass
