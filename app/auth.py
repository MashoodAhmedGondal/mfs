# auth.py
# Write your authentication logic here

from datetime import datetime, timedelta
from jose import JWTError, jwt
from passlib.context import CryptContext
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from database import get_db

SECRET_KEY = "your-secret-key-change-this"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="users/login")
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto") # sDev: Do we need to add bcrypt dependency for this?


# TODO: def hash_password(password: str) → hash a plain text password


# TODO: def verify_password(plain_password, hashed_password) → check if password matches hash


# TODO: def create_access_token(data: dict) → create a JWT token


# TODO: def get_current_user(token, db) → decode token and return the logged in user
