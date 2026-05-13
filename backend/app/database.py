# database.py
# Database connection setup - connects to SQLite using settings from .env

from sqlalchemy import create_engine, event
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

from backend.app.config import settings


# Create the engine using DATABASE_URL from .env
engine = create_engine(
    settings.DATABASE_URL,
    connect_args={"check_same_thread": False}  # needed only for SQLite
)

# ✅ enable foreign key enforcement for SQLite
@event.listens_for(engine, "connect")
def enable_foreign_keys(dbapi_connection, connection_record):
    cursor = dbapi_connection.cursor()
    cursor.execute("PRAGMA foreign_keys=ON")
    cursor.close()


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



from contextlib import contextmanager

# get_ws_db — works anywhere with "with" the bloc
@contextmanager
def get_ws_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()