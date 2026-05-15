# db/db_user.py
# All database functions for User
# These are called by routers/users.py

from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from backend.app.models.user import DBUser
from backend.app.schemas.user import UserCreate, UserUpdate
from fastapi import HTTPException,status
from .hash import Hash


# ─────────────────────────────────────────────
# CREATE
# ─────────────────────────────────────────────

def create_user(db: Session, request: UserCreate):
    # existing_email = db.query(User).filter(User.email == request.email).first()
    # if existing_email:
    #     raise HTTPException(status_code=400, detail="Email already registered!")
    #
    # existing_username = db.query(User).filter(User.username == request.username).first()
    # if existing_username:
    #     raise HTTPException(status_code=400, detail="Username already taken!")

    new_user = DBUser(
        username=request.username,
        email=request.email,
        bio=request.bio,
        hashed_password=Hash.hash(request.password)
    )
    db.add(new_user)
    try:
        db.commit()
        db.refresh(new_user)
        return new_user
    except IntegrityError as e:
        db.rollback()
        # check which field caused the error
        error = str(e.orig).lower()
        if "email" in error:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered"
            )
        elif "username" in error:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Username already taken"
            )


# ─────────────────────────────────────────────
# READ
# ─────────────────────────────────────────────

def get_user_by_id(db: Session, user_id: int):
    database_user_by_id = db.query(DBUser).filter(DBUser.id == user_id).first()

    if not database_user_by_id:
        raise HTTPException(status_code=404, detail="User not found")
    return database_user_by_id


def get_user_by_email(db: Session, email: str):
    database_user_by_email = db.query(DBUser).filter(DBUser.email == email).first()
    return database_user_by_email

def get_user_by_username(db: Session, username: str):
    database_user_by_username = db.query(DBUser).filter(DBUser.username == username).first()
    return database_user_by_username


def get_all_users(db: Session):
    users = db.query(DBUser).all()
    return users

# ─────────────────────────────────────────────
# UPDATE
# ─────────────────────────────────────────────

def update_user(db: Session, request: UserUpdate, current_user: DBUser):
    user = db.query(DBUser).filter(DBUser.id == current_user.id).first()
    if request.username is not None:
        user.username = request.username

    if request.email is not None:
        user.email = request.email

    if request.bio is not None:
        user.bio = request.bio

    db.commit()
    db.refresh(user)
    return user

def update_password(db: Session, request:UserUpdate, current_user: DBUser):
    user = db.query(DBUser).filter(DBUser.id == current_user.id).first()

    if request.new_password is not None and request.old_password is not None:
        if Hash.verify(user.hashed_password, request.old_password):
            user.hashed_password = Hash.hash(request.new_password)
        else:
            raise HTTPException(status_code=400, detail="Entered password is incorrect")

    db.commit()
    db.refresh(user)
    return {"message" : "Password Updated Successfully"}
# ─────────────────────────────────────────────
# DELETE
# ─────────────────────────────────────────────

# def delete_user(db: Session, current_user: User):
#     user = db.query(User).filter(User.id == current_user.id).first()
#     if not user:
#         raise HTTPException(status_code=400, detail="User does not exist")

#     db.delete(user)
#     db.commit()
#     return {"message": "Account deleted successfully"}
