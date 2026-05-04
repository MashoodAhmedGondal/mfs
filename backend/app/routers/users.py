# routers/users.py
# User endpoints - fill in the logic in the TODO sections

from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from backend.app.database import get_db
from backend.app.models.user import User
from backend.app.schemas.user import UserCreate, UserUpdate, UserResponse, TokenResponse

router = APIRouter(prefix="/users", tags=["Users"])


# ─────────────────────────────────────────────
# CREATE - Register a new user
# ─────────────────────────────────────────────

@router.post("/register", response_model=UserResponse, status_code=201)
def register(user_data: UserCreate, db: Session = Depends(get_db)):
    # TODO: Check if email already exists → raise 400 if it does
    # TODO: Check if username already exists → raise 400 if it does
    # TODO: Hash the password using passlib
    # TODO: Create new User object and save to database
    # TODO: Return the new user
    pass


# ─────────────────────────────────────────────
# CREATE - Login and get JWT token
# ─────────────────────────────────────────────

@router.post("/login", response_model=TokenResponse)
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    # TODO: Find user by email (form_data.username contains the email)
    # TODO: Raise 401 if user not found
    # TODO: Verify password using passlib
    # TODO: Raise 401 if password is wrong
    # TODO: Create JWT token using python-jose
    # TODO: Return token
    pass


# ─────────────────────────────────────────────
# READ - Get my own profile
# ─────────────────────────────────────────────

@router.get("/me/profile", response_model=UserResponse)
def get_my_profile():
    # TODO: Add current_user dependency from auth
    # TODO: Return current logged in user
    pass


# ─────────────────────────────────────────────
# READ - Get any user by ID
# ─────────────────────────────────────────────

@router.get("/{user_id}", response_model=UserResponse)
def get_user(user_id: int, db: Session = Depends(get_db)):
    # TODO: Find user by ID
    # TODO: Raise 404 if not found
    # TODO: Return user
    pass


# ─────────────────────────────────────────────
# UPDATE - Update my own profile
# ─────────────────────────────────────────────

@router.put("/me/profile", response_model=UserResponse)
def update_profile(update_data: UserUpdate, db: Session = Depends(get_db)):
    # TODO: Add current_user dependency from auth
    # TODO: Update username if provided
    # TODO: Update bio if provided
    # TODO: Save changes and return updated user
    pass


# ─────────────────────────────────────────────
# DELETE - Delete my own account
# ─────────────────────────────────────────────

@router.delete("/me", status_code=204)
def delete_account(db: Session = Depends(get_db)):
    # TODO: Add current_user dependency from auth
    # TODO: Delete current user from database
    pass
