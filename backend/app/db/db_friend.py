# db/db_friend.py
# All database functions for Friendship
# These are called by routers/friends.py

from sqlalchemy.orm import Session
from backend.app.models.friend import Friendship


# ─────────────────────────────────────────────
# CREATE
# ─────────────────────────────────────────────

def send_friend_request(db: Session, sender_id: int, receiver_id: int):
    # TODO: Raise 400 if sender_id == receiver_id (cannot add yourself)
    # TODO: Check receiver user exists → raise 404 if not
    # TODO: Check if friendship already exists → raise 400 if it does
    # TODO: Create new Friendship with status "pending"
    # TODO: db.add → db.commit → db.refresh
    # TODO: return new friendship
    pass


# ─────────────────────────────────────────────
# READ
# ─────────────────────────────────────────────

def get_all_friends(db: Session, user_id: int):
    # TODO: Get all friendships where status == "accepted"
    # TODO: Filter where sender_id == user_id OR receiver_id == user_id
    # TODO: return list
    pass


def get_pending_requests(db: Session, user_id: int):
    # TODO: Get all friendships where receiver_id == user_id
    # TODO: Filter where status == "pending"
    # TODO: return list
    pass


def get_friend_ids(db: Session, user_id: int):
    # TODO: Get all accepted friendships for user
    # TODO: Extract and return a list of friend user IDs
    # TODO: Used by posts feed to know whose posts to show
    pass


# ─────────────────────────────────────────────
# UPDATE
# ─────────────────────────────────────────────

def accept_request(db: Session, request_id: int, current_user_id: int):
    # TODO: Find friendship by ID → raise 404 if not found
    # TODO: Check receiver_id == current_user_id → raise 403 if not
    # TODO: Check status is "pending" → raise 400 if not
    # TODO: Set status to "accepted"
    # TODO: db.commit → db.refresh
    # TODO: return updated friendship
    pass


def deny_request(db: Session, request_id: int, current_user_id: int):
    # TODO: Find friendship by ID → raise 404 if not found
    # TODO: Check receiver_id == current_user_id → raise 403 if not
    # TODO: Set status to "denied"
    # TODO: db.commit → db.refresh
    # TODO: return updated friendship
    pass


# ─────────────────────────────────────────────
# DELETE
# ─────────────────────────────────────────────

def remove_friend(db: Session, friendship_id: int, current_user_id: int):
    # TODO: Find friendship by ID → raise 404 if not found
    # TODO: Check current_user_id is sender OR receiver → raise 403 if not
    # TODO: db.delete → db.commit
    pass
