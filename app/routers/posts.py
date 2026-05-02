# routers/posts.py
# Post endpoints - write your logic in the TODO sections

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from models.post import Post
from models.user import User
from schemas.post import PostCreate, PostUpdate, PostResponse
from auth import get_current_user

router = APIRouter(prefix="/posts", tags=["Posts"])


# ─────────────────────────────────────────────
# CREATE - Create a post
# ─────────────────────────────────────────────

@router.post("/", response_model=PostResponse, status_code=201)
def create_post(post_data: PostCreate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    # TODO: Create new post with current_user.id as author
    # TODO: Save to database
    # TODO: Return new post
    pass


# ─────────────────────────────────────────────
# READ - Get my personal wall
# ─────────────────────────────────────────────

@router.get("/me", response_model=List[PostResponse])
def get_my_wall(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    # TODO: Get all posts where user_id == current_user.id
    # TODO: Order by newest first
    # TODO: Return list of posts
    pass


# ─────────────────────────────────────────────
# READ - Get friends feed
# ─────────────────────────────────────────────

@router.get("/feed", response_model=List[PostResponse])
def get_friends_feed(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    # TODO: Find all accepted friendships
    # TODO: Collect all friend IDs
    # TODO: Get posts from all those friends
    # TODO: Order by newest first
    # TODO: Return list of posts
    pass


# ─────────────────────────────────────────────
# READ - Get single post
# ─────────────────────────────────────────────

@router.get("/{post_id}", response_model=PostResponse)
def get_post(post_id: int, db: Session = Depends(get_db)):
    # TODO: Find post by ID
    # TODO: Return 404 if not found
    # TODO: Return post
    pass


# ─────────────────────────────────────────────
# UPDATE - Edit a post
# ─────────────────────────────────────────────

@router.put("/{post_id}", response_model=PostResponse)
def update_post(post_id: int, update_data: PostUpdate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    # TODO: Find post by ID
    # TODO: Check if current_user is the author (403 if not)
    # TODO: Update content
    # TODO: Save and return updated post
    pass


# ─────────────────────────────────────────────
# DELETE - Delete a post
# ─────────────────────────────────────────────

@router.delete("/{post_id}", status_code=204)
def delete_post(post_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    # TODO: Find post by ID
    # TODO: Check if current_user is the author (403 if not)
    # TODO: Delete post from database
    pass
