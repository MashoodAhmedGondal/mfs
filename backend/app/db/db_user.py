# db/db_user.py
# All database functions for User
# These are called by routers/users.py

from sqlalchemy.orm import Session
from backend.app.models.user import User
from backend.app.schemas.user import UserCreate, UserUpdate
from fastapi import HTTPException
from .hash import Hash


# ─────────────────────────────────────────────
# CREATE
# ─────────────────────────────────────────────

def create_user(db: Session, request: UserCreate):
    new_user = User(
        username=request.username,
        email=request.email,
        bio=request.bio,
        hashed_password= Hash.bcrypt(request.password)

    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user
    # TODO: Check if email already exists → raise 400 if it does
    # TODO: Check if username already exists → raise 400 if it does
    # TODO: Hash the password using passlib
    # TODO: Create new User object
    # TODO: db.add(new_user)
    # TODO: db.commit()
    # TODO: db.refresh(new_user)
    # TODO: return new_user


# ─────────────────────────────────────────────
# READ
# ─────────────────────────────────────────────

def get_user_by_id(db: Session, user_id: int):
    database_user_by_id = db.query(User).filter(User.id == user_id).first()
    return database_user_by_id
    # TODO: db.query(User).filter(User.id == user_id).first()
    # TODO: raise 404 if not found
    # TODO: return user


def get_user_by_email(db: Session, email: str):
    database_user_by_email = db.query(User).filter(User.email == email).first()
    return database_user_by_email
    # TODO: db.query(User).filter(User.email == email).first()
    # TODO: return user or None

def get_user_by_username(db: Session, username: str):
    database_user_by_username = db.query(User).filter(User.username == username).first()
    return database_user_by_username
    # TODO: db.query(User).filter(User.email == email).first()
    # TODO: return user or None


def get_all_users(db: Session):
    # TODO: db.query(User).all()
    # TODO: return list of users
    pass


# ─────────────────────────────────────────────
# UPDATE
# ─────────────────────────────────────────────

def update_user(db: Session, request: UserUpdate, current_user: User):
    user = db.query(User).filter(User.id == current_user.id).first()
    if request.username is not None:
        user.username = request.username

    if request.email is not None:
        user.email = request.email

    if request.new_password is not None and request.old_password is not None:
        if Hash.verify(user.hashed_password, request.old_password):
            user.hashed_password = Hash.bcrypt(request.new_password)
        else:
            raise HTTPException(status_code=400, detail="Entered password is incorrect")

    if request.bio is not None:
        user.bio = request.bio

    db.commit()
    db.refresh(user)
    return user
    # TODO: Find user by ID → raise 404 if not found
    # TODO: Check current_user.id == user_id → raise 403 if not
    # TODO: Update username if provided
    # TODO: Update bio if provided
    # TODO: db.commit()
    # TODO: db.refresh(user)
    # TODO: return updated user


# ─────────────────────────────────────────────
# DELETE
# ─────────────────────────────────────────────

def delete_user(db: Session, current_user: User):
    print(f"current_user.id: {current_user.id}")  # ← ADD
    print(f"current_user type: {type(current_user)}")  # ← ADD
    user = db.query(User).filter(User.id == current_user.id).first()
    print(f"user found: {user}")  # ← ADD
    print(f"user id: {user.id if user else 'NOT FOUND'}")  # ← ADD

    if not user:
        raise HTTPException(status_code=400, detail="User does not exist")

    db.delete(user)
    db.commit()
    return {"message": "Account deleted successfully"}
    # TODO: Find user by ID → raise 404 if not found
    # TODO: Check current_user.id == user_id → raise 403 if not
    # TODO: db.delete(user)
    # TODO: db.commit()
