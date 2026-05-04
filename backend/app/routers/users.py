# routers/users.py
# Takes input from user → calls db function → returns response

from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from backend.app.database import get_db
from backend.app.schemas.user import UserCreate, UserUpdate, UserResponse, TokenResponse
from backend.app.db import db_user
from typing import List

router = APIRouter(prefix="/users", tags=["Users"])


@router.post("/register", response_model=UserResponse, status_code=201)
def register(user_data: UserCreate, db: Session = Depends(get_db)):
    # TODO: Call db_user.create_user(db, user_data)
    return db_user.create_user(db, user_data)


@router.post("/login", response_model=TokenResponse)
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    # TODO: Call db_user.get_user_by_email to find user
    # TODO: Verify password
    # TODO: Create and return JWT token
    pass


@router.get("/me/profile", response_model=UserResponse)
def get_my_profile():
    # TODO: Add current_user dependency from auth
    # TODO: return current_user
    pass



# Only testing !!!
@router.get("/all_users", response_model=List[UserResponse])
def get_user(db: Session = Depends(get_db)):
    return db_user.get_all_users(db)


@router.get("/{user_id}", response_model=UserResponse)
def get_user(user_id: int, db: Session = Depends(get_db)):
    # TODO: Call db_user.get_user_by_id(db, user_id)
    return db_user.get_user_by_id(db, user_id)


@router.put("/me/profile", response_model=UserResponse)
def update_profile(update_data: UserUpdate, db: Session = Depends(get_db)):
    # TODO: Add current_user dependency from auth
    # TODO: Call db_user.update_user(db, current_user.id, update_data, current_user)
    pass


@router.delete("/me", status_code=204)
def delete_account(db: Session = Depends(get_db)):
    # TODO: Add current_user dependency from auth
    # TODO: Call db_user.delete_user(db, current_user.id, current_user)
    pass
