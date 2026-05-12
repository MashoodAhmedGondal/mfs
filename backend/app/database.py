# database.py
# Database connection setup - connects to SQLite using settings from .env

from sqlalchemy import create_engine, event, Engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from backend.app.config import settings


# Enable foreign key constraints for SQLite
# This event listener runs automatically whenever SQLAlchemy connects to the database
@event.listens_for(Engine, "connect")
def set_sqlite_pragma(dbapi_conn, connection_record):
    """
    Enable foreign key constraints for SQLite databases.
    
    Without this, SQLite ignores foreign key constraints by default!
    This applies to both dev database AND test database (in-memory).
    
    Reference: https://docs.sqlalchemy.org/en/20/dialects/sqlite.html#foreign-key-support
    """
    cursor = dbapi_conn.cursor()
    cursor.execute("PRAGMA foreign_keys=ON")
    cursor.close()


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
