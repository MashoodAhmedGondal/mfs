# database.py
# Database connection setup - connects to SQLite using settings from .env

from sqlalchemy import create_engine, event, Engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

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
