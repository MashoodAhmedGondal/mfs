# routers/users.py
# Takes input from user → calls db function → returns response
from typing import List, Annotated
from backend.app.auth import blacklist_token, oauth2_scheme
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from backend.app.database import get_db
from backend.app.schemas.user import UserCreate, UserUpdate, UserResponse, TokenResponse, UserPasswordUpdate, MessageResponse
from backend.app.db import db_user
from backend.app.auth import create_access_token, get_current_user
from backend.app.models.user import DBUser


router = APIRouter(prefix="/users", tags=["Users"])

DB = Annotated[Session, Depends(get_db)]
CurrentUser = Annotated[DBUser, Depends(get_current_user)]

#✅
@router.post("/register", response_model=UserResponse, status_code=201, summary="Register Endpoint", description="Registering user with username,email and password")
def register(user_data: UserCreate, db: DB):
    return db_user.create_user(db, user_data)

""" ✅✅  With Authorization ✅✅"""
# ❓ The comment above says "With Authorization" but this endpoint doesn't require authentication. Is the comment incorrect?
@router.get("/all", response_model=List[UserResponse],summary="View all account in Database", description="Get all user from database")
def get_all_users(db: Annotated[Session, Depends(get_db)]):
    return db_user.get_all_users(db)

""" ✅✅  With Authorization ✅✅"""
@router.get("/me/profile", response_model=UserResponse,summary="Current user account", description="Current user view his account account with Auth")
def get_my_profile(current_user: Annotated[DBUser, Depends(get_current_user)]):
    return current_user

#✅
@router.get("/{user_id}", response_model=UserResponse,summary="View any user account", description="Using id from parameter to view account details")
def get_user(user_id: int, db: Annotated[Session, Depends(get_db)]):
    return db_user.get_user_by_id(db,user_id)


""" ✅✅  With Authorization ✅✅"""
@router.patch("/me/profile", response_model=UserResponse,summary="Update my account", description="Permanently Update the current user account")
def update_profile(update_data: UserUpdate, db: Annotated[Session, Depends(get_db)], current_user: Annotated[DBUser, Depends(get_current_user)]):
    return db_user.update_user(db,update_data,current_user)

""" ✅✅  With Authorization ✅✅"""
@router.patch("/change/password", response_model=MessageResponse,summary="Update my account", description="Permanently Update the current user account")
def update_password(update_password: UserPasswordUpdate, db: Annotated[Session, Depends(get_db)], current_user: Annotated[DBUser, Depends(get_current_user)]):
    return db_user.update_password(db,update_password,current_user)

# """ ✅✅  With Authorization ✅✅"""
# @router.delete("/me", status_code=200, summary="Delete my account",description="Permanently deletes the current user account")
# def delete_account(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
#     return db_user.delete_user(db,current_user)

@router.post("/logout", status_code=200)
def logout(token: str = Depends(oauth2_scheme), current_user: DBUser = Depends(get_current_user)):
    blacklist_token(token)
    return {
        "message": f"Goodbye {current_user.username}! Logged out successfully!"
    }