# routers/posts.py
# Post endpoints - fill in the logic in the TODO sections

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from backend.app.database import get_db
from backend.app.models.post import Post
from backend.app.schemas.post import PostCreate, PostUpdate, PostResponse

router = APIRouter(prefix="/posts", tags=["Posts"])


# ─────────────────────────────────────────────
# CREATE - Create a new post
# ─────────────────────────────────────────────

@router.post("/", status_code=201)
def create_post(post_data: PostCreate, db: Session = Depends(get_db)):
    # TODO: Add current_user dependency from auth
    # TODO: Create new Post with current_user.id as user_id
    # TODO: Save to database
    # TODO: Return new post
    pass


# ─────────────────────────────────────────────
# READ - Get my personal wall
# ─────────────────────────────────────────────

@router.get("/me")
def get_my_wall(db: Session = Depends(get_db)):
    # TODO: Add current_user dependency from auth
    # TODO: Get all posts where user_id == current_user.id
    # TODO: Order by newest first (created_at descending)
    # TODO: Return list of posts
    pass


# ─────────────────────────────────────────────
# READ - Get friends feed (all friends posts combined)
# ─────────────────────────────────────────────

@router.get("/feed")
def get_friends_feed(db: Session = Depends(get_db)):
    # TODO: Add current_user dependency from auth
    # TODO: Find all accepted friendships for current_user
    # TODO: Collect all friend user IDs
    # TODO: Get all posts from those friends
    # TODO: Order by newest first
    # TODO: Return list of posts
    pass


# ─────────────────────────────────────────────
# READ - Get a single post by ID
# ─────────────────────────────────────────────

@router.get("/{post_id}")
def get_post(post_id: int, db: Session = Depends(get_db)):
    # TODO: Find post by ID
    # TODO: Raise 404 if not found
    # TODO: Return post
    pass


# ─────────────────────────────────────────────
# UPDATE - Edit a post
# ─────────────────────────────────────────────

@router.put("/{post_id}")
def update_post(post_id: int, update_data: PostUpdate, db: Session = Depends(get_db)):
    # TODO: Add current_user dependency from auth
    # TODO: Find post by ID → raise 404 if not found
    # TODO: Check if current_user is the author → raise 403 if not
    # TODO: Update content
    # TODO: Save and return updated post
    pass


# ─────────────────────────────────────────────
# DELETE - Delete a post
# ─────────────────────────────────────────────

@router.delete("/{post_id}", status_code=204)
def delete_post(post_id: int, db: Session = Depends(get_db)):
    # TODO: Add current_user dependency from auth
    # TODO: Find post by ID → raise 404 if not found
    # TODO: Check if current_user is the author → raise 403 if not
    # TODO: Delete post from database
    pass
