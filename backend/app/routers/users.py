# routers/users.py
# Takes input from user → calls db function → returns response

from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from sqlalchemy.sql.functions import current_user
from datetime import datetime, timedelta
from backend.app.auth import ACCESS_TOKEN_EXPIRE_MINUTES
from backend.app.database import get_db
from backend.app.schemas.user import UserCreate, UserUpdate, UserResponse, TokenResponse
from backend.app.db import db_user
from backend.app.auth import create_access_token, get_current_user
from backend.app.db.hash import Hash
from backend.app.models.user import User


router = APIRouter(prefix="/users", tags=["Users"])

#✅
@router.post("/register", response_model=UserResponse, status_code=201, summary="Register Endpoint", description="Registering user with username,email and password")
def register(user_data: UserCreate, db: Session = Depends(get_db)):
    existing_user = db_user.get_user_by_email(db, user_data.email)
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")

    existing_user = db_user.get_user_by_username(db, user_data.username)
    if existing_user:
        raise HTTPException(status_code=400, detail="Username already registered")
    # TODO: Call db_user.create_user(db, user_data)
    return db_user.create_user(db, user_data)

#✅
@router.post("/login", response_model=TokenResponse, summary="Login Endpoint", description="Simple login with username and password")
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db_user.get_user_by_username(db, form_data.username)
    if not user:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    if not Hash.verify(user.hashed_password, form_data.password):
        raise HTTPException(status_code=401, detail="Password is incorrect")

    token_data = create_access_token(data={"sub": str(user.id)})
    return {
        "access_token": token_data["token"],
        "token_type": "bearer",
        "session_started": token_data["login_time"].strftime("%I:%M:%S %p"),
        "session_expires": token_data["expire_time"].strftime("%I:%M:%S %p"),
        "expires_in_minutes": ACCESS_TOKEN_EXPIRE_MINUTES
    }
    # TODO: Call db_user.get_user_by_email to find user
    # TODO: Verify password
    # TODO: Create and return JWT token

""" ✅✅  With Authorization ✅✅"""""
@router.get("/me/profile", response_model=UserResponse,summary="Current user account", description="Current user view his account account with Auth")
def get_my_profile(current_user: User = Depends(get_current_user)):
    return current_user
    # TODO: Add current_user dependency from auth
    # TODO: return current_user


#✅
@router.get("/{user_id}", response_model=UserResponse,summary="View any user account", description="Using id from parameter to view account details")
def get_user(user_id: int, db: Session = Depends(get_db)):
    user = db_user.get_user_by_id(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user
    # TODO: Call db_user.get_user_by_id(db, user_id)


""" ✅✅  With Authorization ✅✅"""
@router.put("/me/profile", response_model=UserResponse,summary="Update my account", description="Permanently Update the current user account")
def update_profile(update_data: UserUpdate, db: Session = Depends(get_db),current_user: User = Depends(get_current_user)):
    return db_user.update_user(db,update_data,current_user)
    # TODO: Add current_user dependency from auth
    # TODO: Call db_user.update_user(db, current_user.id, update_data, current_user)


# """ ✅✅  With Authorization ✅✅"""
# @router.delete("/me", status_code=200, summary="Delete my account",description="Permanently deletes the current user account")
# def delete_account(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
#     return db_user.delete_user(db,current_user)
#     # TODO: Add current_user dependency from auth
#     # TODO: Call db_user.delete_user(db, current_user.id, current_user)

