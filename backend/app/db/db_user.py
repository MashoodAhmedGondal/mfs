# db/db_user.py
# All database functions for User
# These are called by routers/users.py

from sqlalchemy.orm import Session
from backend.app.models.user import User
from backend.app.schemas.user import UserCreate, UserUpdate


# ─────────────────────────────────────────────
# CREATE
# ─────────────────────────────────────────────

def create_user(db: Session, request: UserCreate):
    # TODO: Check if email already exists → raise 400 if it does
    # TODO: Check if username already exists → raise 400 if it does
    # TODO: Hash the password using passlib
    # TODO: Create new User object
    # TODO: db.add(new_user)
    # TODO: db.commit()
    # TODO: db.refresh(new_user)
    # TODO: return new_user
    # pass
    new_user = User(
        username=request.username,
        email=request.email,
        hashed_password=request.password,
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

# ─────────────────────────────────────────────
# READ
# ─────────────────────────────────────────────

def get_user_by_id(db: Session, user_id: int):
    # TODO: db.query(User).filter(User.id == user_id).first()
    # TODO: raise 404 if not found
    # TODO: return user
    pass


def get_user_by_email(db: Session, email: str):
    # TODO: db.query(User).filter(User.email == email).first()
    # TODO: return user or None
    pass


def get_all_users(db: Session):
    # TODO: db.query(User).all()
    # TODO: return list of users
    # pass
    return db.query(User).all()

# ─────────────────────────────────────────────
# UPDATE
# ─────────────────────────────────────────────

def update_user(db: Session, user_id: int, request: UserUpdate, current_user: User):
    # TODO: Find user by ID → raise 404 if not found
    # TODO: Check current_user.id == user_id → raise 403 if not
    # TODO: Update username if provided
    # TODO: Update bio if provided
    # TODO: db.commit()
    # TODO: db.refresh(user)
    # TODO: return updated user
    pass


# ─────────────────────────────────────────────
# DELETE
# ─────────────────────────────────────────────

def delete_user(db: Session, user_id: int, current_user: User):
    # TODO: Find user by ID → raise 404 if not found
    # TODO: Check current_user.id == user_id → raise 403 if not
    # TODO: db.delete(user)
    # TODO: db.commit()
    pass
