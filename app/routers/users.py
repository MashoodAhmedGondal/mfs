# routers/users.py
# User endpoints - write your logic in the TODO sections

from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from database import get_db
from models.user import User
from schemas.user import UserCreate, UserUpdate, UserResponse, TokenResponse
from auth import get_current_user

router = APIRouter(prefix="/users", tags=["Users"])


# ─────────────────────────────────────────────
# CREATE - Register
# ─────────────────────────────────────────────

@router.post("/register", response_model=UserResponse, status_code=201)
def register(user_data: UserCreate, db: Session = Depends(get_db)):
    # TODO: Check if email already exists
    # TODO: Check if username already exists
    # TODO: Hash the password
    # TODO: Save new user to database
    # TODO: Return the new user
    pass


# ─────────────────────────────────────────────
# CREATE - Login
# ─────────────────────────────────────────────

@router.post("/login", response_model=TokenResponse)
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    # TODO: Find user by email
    # TODO: Verify password
    # TODO: Create JWT token
    # TODO: Return token
    pass


# ─────────────────────────────────────────────
# READ - Get my profile
# ─────────────────────────────────────────────

@router.get("/me/profile", response_model=UserResponse)
def get_my_profile(current_user: User = Depends(get_current_user)):
    # TODO: Return current logged in user
    pass


# ─────────────────────────────────────────────
# READ - Get any user by ID
# ─────────────────────────────────────────────

@router.get("/{user_id}", response_model=UserResponse)
def get_user(user_id: int, db: Session = Depends(get_db)):
    # TODO: Find user by ID
    # TODO: Return 404 if not found
    # TODO: Return user
    pass


# ─────────────────────────────────────────────
# UPDATE - Update my profile
# ─────────────────────────────────────────────

@router.put("/me/profile", response_model=UserResponse)
def update_profile(update_data: UserUpdate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    # TODO: Update username if provided
    # TODO: Update bio if provided
    # TODO: Save and return updated user
    pass


# ─────────────────────────────────────────────
# DELETE - Delete my account
# ─────────────────────────────────────────────

@router.delete("/me", status_code=204)
def delete_account(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    # TODO: Delete current user from database
    pass
