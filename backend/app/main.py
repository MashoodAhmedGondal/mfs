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

import fastapi
import uvicorn
from fastapi import FastAPI
from backend.app.config import settings
from backend.app.database import engine, Base

# Import all models so tables get created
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
# app.include_router(groups.router)    # /groups endpoints
# app.include_router(messages.router)  # /messages endpoints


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