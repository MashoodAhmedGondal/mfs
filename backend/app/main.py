"""
FastAPI Application - Main Entry Point

Quick Start:
   1. Run `uv sync` from project root
   2. Activate virtual environment
   3. Create .env file from .env.example
   4. Generate SECRET_KEY: `openssl rand -hex 32`
   5. Run `fastapi dev` from project root
   6. Visit http://localhost:8000/docs
"""
from importlib import reload
from typing import Annotated
from datetime import timedelta

import fastapi
import uvicorn
from fastapi import FastAPI, Depends
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from backend.app.exceptions import integrity_exception_handler
from backend.app.config import settings
from backend.app.database import engine, Base, get_db
from backend.app.schemas.user import TokenResponse
from backend.app.auth import authenticate_user, create_access_token
from backend.app.exceptions import credentials_exception
import backend.app.models.message

# ⚠️ Import all models so tables get created, it's possible because all the models are imported in the __init__.py file of the models package
import backend.app.models 

# Import all routers
from backend.app.routers import users, posts, friends, groups, messages

# ==============================================================================
# CREATE DATABASE TABLES
# ==============================================================================

Base.metadata.create_all(bind=engine)

# ==============================================================================
# CREATE THE FASTAPI APP
# ==============================================================================

app = FastAPI(
    title=settings.APP_NAME,
    debug=settings.DEBUG,
)

# ==============================================================================
# CONNECT ALL ROUTERS
# ==============================================================================

app.include_router(users.router)     # /users endpoints
app.include_router(posts.router)     # /posts endpoints
app.include_router(friends.router)   # /friends endpoints
app.include_router(groups.router)    # /groups endpoints
app.include_router(messages.router)
app.include_router(messages.router)  # /messages endpoints

app.add_exception_handler(IntegrityError, integrity_exception_handler)

# ==============================================================================
# AUTHENTICATION ENDPOINT
# ==============================================================================

@app.post("/token", response_model=TokenResponse, tags=["Authentication"])
def login_for_access_token(
    form_data: Annotated[OAuth2PasswordRequestForm, Depends()],
    db: Annotated[Session, Depends(get_db)]
) -> TokenResponse:
    """OAuth2 compatible token login, get an access token for future requests"""
    user = authenticate_user(db, form_data.username, form_data.password)
    if not user:
        raise credentials_exception
    
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": str(user.id)}, expires_delta=access_token_expires
    )
    return TokenResponse(access_token=access_token, token_type="bearer")


# ==============================================================================
# BASE ENDPOINTS
# ==============================================================================

@app.get("/")
def read_root():
    return {
        "message": "Mashood , Selim  , Furkan!",
        "app_name": settings.APP_NAME,
        "environment": settings.ENVIRONMENT,
        "debug_mode": settings.DEBUG,
        "docs": "/docs",
    }


# @app.get("/config")
# def get_config():
#     return {
#         "app_name": settings.APP_NAME,
#         "environment": settings.ENVIRONMENT,
#         "debug": settings.DEBUG,
#         "database": settings.DATABASE_URL,
#         "log_level": settings.LOG_LEVEL,
#     }


# @app.get("/health")
# def health_check():
#     return {
#         "status": "healthy",
#         "environment": settings.ENVIRONMENT,
#     }


# # for starting to debug
# if __name__ == '__main__':
#     uvicorn.run(
#         "main:app",
#         host="127.0.0.1",
#         port=8000,
#         reload=False,
#         log_level="debug" # "info" | "error"
#     )