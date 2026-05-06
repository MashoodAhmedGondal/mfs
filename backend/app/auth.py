from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
from jose import jwt, JWTError, ExpiredSignatureError
from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from backend.app.config import settings
from backend.app.database import get_db

ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30
NETHERLANDS_TZ = ZoneInfo("Europe/Amsterdam") # ❓Learn: ZoneInfo is a built-in Python module for timezone handling, available in Python 3.9+. It provides access to the IANA time zone database, allowing us to work with timezones like "Europe/Amsterdam" without external dependencies. This ensures our timestamps are consistent with the local time in the Netherlands, which is important for our app's users and logs.

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="users/login")


def get_netherlands_time():
    """Get current time in Netherlands timezone for database timestamps"""
    return datetime.now(NETHERLANDS_TZ)


def create_access_token(data: dict) -> dict:
    to_encode = data.copy()

    login_time = datetime.now(NETHERLANDS_TZ)
    expire = login_time + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)

    to_encode.update({"exp": expire})

    token = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=ALGORITHM)

    return {
        "token": token,
        "login_time": login_time,
        "expire_time": expire
    }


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
            raise HTTPException(status_code=401, detail="Could not validate credentials")

    except ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Session expired! Please login again.")

    except JWTError:
        raise HTTPException(status_code=401, detail="Could not validate credentials")

    user = db.execute(
        select(User).where(User.id == int(user_id))
    ).scalar_one_or_none()

    if user is None:
        raise HTTPException(status_code=401, detail="User not found!")

    return user