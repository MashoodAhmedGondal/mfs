from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo
import jwt
from jwt.exceptions import InvalidTokenError
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from backend.app.config import settings
from backend.app.database import get_db

ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30
NETHERLANDS_TZ = ZoneInfo("Europe/Amsterdam")  # For database timestamps

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

# Standard credentials exception for 401 errors
credentials_exception = HTTPException(
    status_code=status.HTTP_401_UNAUTHORIZED,
    detail="Could not validate credentials",
    headers={"WWW-Authenticate": "Bearer"},
)


def get_netherlands_time():
    """Get current time in Netherlands timezone for database timestamps"""
    return datetime.now(NETHERLANDS_TZ)


def create_access_token(data: dict, expires_delta: timedelta | None = None) -> str:
    """Create a JWT access token with optional custom expiration"""
    to_encode = data.copy()
    
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(minutes=15)
    
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt


def authenticate_user(db: Session, username: str, password: str):
    """Authenticate a user with timing-attack protection"""
    from backend.app.db import db_user
    from backend.app.db.hash import Hash, DUMMY_HASH
    
    user = db_user.get_user_by_username(db, username)
    if not user:
        # Timing-attack protection: verify dummy hash even when user doesn't exist
        Hash.verify(DUMMY_HASH, password)
        return False
    if not Hash.verify(user.hashed_password, password):
        return False
    return user


def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
):
    from sqlalchemy import select
    from backend.app.models.user import User

    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[ALGORITHM])
        user_id: str = payload.get("sub")
        if user_id is None:
            raise credentials_exception
    except InvalidTokenError:
        raise credentials_exception

    user = db.execute(
        select(User).where(User.id == int(user_id))
    ).scalar_one_or_none()

    if user is None:
        raise credentials_exception

    return user