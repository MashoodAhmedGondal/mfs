from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo
import jwt
from jwt.exceptions import InvalidTokenError
from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from backend.app.config import settings
from backend.app.database import get_db
from backend.app.exceptions import credentials_exception

NETHERLANDS_TZ = ZoneInfo("Europe/Amsterdam")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")
ALGORITHM = settings.ALGORITHM
ACCESS_TOKEN_EXPIRE_MINUTES = settings.ACCESS_TOKEN_EXPIRE_MINUTES

# ─────────────────────────────────────────────
# BLACKLIST
# ─────────────────────────────────────────────
blacklisted_tokens = {}  # {token: expiry_timestamp}


def clean_expired_tokens():
    now = datetime.utcnow().timestamp()
    expired = [token for token, exp in blacklisted_tokens.items() if exp < now]
    for token in expired:
        del blacklisted_tokens[token]
    if expired:
        print(f"Cleaned {len(expired)} expired tokens!")


def blacklist_token(token: str):
    payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[ALGORITHM])
    expire = payload.get("exp")
    blacklisted_tokens[token] = expire
    print(f"Token blacklisted! Total blacklisted: {len(blacklisted_tokens)}")


def is_token_blacklisted(token: str) -> bool:
    clean_expired_tokens()
    return token in blacklisted_tokens


# ─────────────────────────────────────────────
# HELPER FUNCTIONS
# ─────────────────────────────────────────────
def get_netherlands_time():
    """Get current time in Netherlands timezone for database timestamps"""
    return datetime.now(NETHERLANDS_TZ)


def create_access_token(data: dict, expires_delta: timedelta | None = None) -> str:
    """Create a JWT access token with optional custom expiration"""
    to_encode = data.copy()

    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)

    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)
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


# ─────────────────────────────────────────────
# GET CURRENT USER
# ─────────────────────────────────────────────
def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
):
    from sqlalchemy import select
    from backend.app.models.user import DBUser

    # ✅ Check blacklist first!
    if is_token_blacklisted(token):
        raise HTTPException(
            status_code=401,
            detail="Token has been invalidated. Please login again!"
        )

    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        user_id: str = payload.get("sub")
        if user_id is None:
            raise credentials_exception
    except InvalidTokenError:
        raise credentials_exception

    user = db.execute(
        select(DBUser).where(DBUser.id == int(user_id))
    ).scalar_one_or_none()

    if user is None:
        raise credentials_exception

    return user