# database.py
# Database connection setup - connects to SQLite using settings from .env

from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from backend.app.config import settings


# Create the engine using DATABASE_URL from .env
engine = create_engine(
    settings.DATABASE_URL,
    connect_args={"check_same_thread": False}  # needed only for SQLite
)


# Session factory - each request gets its own session
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


# All models inherit from this Base
Base = declarative_base()


# Dependency - gives a database session to each endpoint
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
