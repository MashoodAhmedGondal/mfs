"""
Pytest Configuration and Shared Fixtures

This file contains fixtures that are automatically available to all test files.
Pytest automatically discovers conftest.py and makes its fixtures available.

🎓 LEARNING NOTES:
==================

What are fixtures?
------------------
Fixtures are reusable test setup code. Instead of duplicating setup in every test,
you define it once and pytest injects it where needed.

Example:
    def test_something(client):  # pytest automatically calls client() fixture
        response = client.get("/")
        assert response.status_code == 200

Why conftest.py?
----------------
- Fixtures defined here are available to ALL test files in this directory
- Pytest automatically discovers it (no imports needed)
- Perfect for shared setup like database sessions, test clients, etc.

Reference: https://docs.pytest.org/en/latest/reference/fixtures.html
"""

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, event
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from backend.app.main import app
from backend.app.database import Base, get_db

# Import all models so Base.metadata knows about them
# SQLAlchemy only creates tables for models that have been imported
import backend.app.models  # noqa: F401 - imports all models via __init__.py


@pytest.fixture(scope="function")
def test_db():
    """
    Create a fresh in-memory SQLite database for each test.
    
    🎓 WHAT THIS DOES:
    ------------------
    1. Creates a new in-memory database (fast, isolated)
    2. Creates all tables (User, Post, Friend, etc.)
    3. Provides a database session to the test
    4. Cleans up after the test completes
    
    🎓 WHY IN-MEMORY?
    -----------------
    - Fast: No disk I/O
    - Isolated: Each test gets a fresh database
    - No cleanup needed: Database disappears when test ends
    - Perfect for simple tests that don't need to inspect data between runs
    
    🎓 SCOPE="FUNCTION":
    --------------------
    - Creates a new database for EACH test function
    - Ensures tests don't interfere with each other
    - Alternative scopes: "module" (per file), "session" (per test run)
    
    Reference: https://fastapi.tiangolo.com/tutorial/testing/#using-testclient
    """
    # Create in-memory SQLite database engine
    # Use StaticPool to ensure all connections use the same in-memory database
    # Without this, each connection would get a separate database!
    engine = create_engine(
        "sqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool
    )
    
    # Enable foreign key enforcement for SQLite test database
    from sqlalchemy import event
    @event.listens_for(engine, "connect")
    def enable_foreign_keys(dbapi_connection, connection_record):
        cursor = dbapi_connection.cursor()
        cursor.execute("PRAGMA foreign_keys=ON")
        cursor.close()
    
    # Create all tables in the test database
    Base.metadata.create_all(bind=engine)
    
    # Create a session factory for this test database
    TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    
    # Create and yield a session
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()
        # Drop all tables after test completes
        Base.metadata.drop_all(bind=engine)


@pytest.fixture(scope="function")
def client(test_db):
    """
    Create a FastAPI TestClient with test database dependency override.
    
    🎓 WHAT THIS DOES:
    ------------------
    1. Takes the test_db fixture as input (dependency injection!)
    2. Overrides the app's get_db() to use test_db instead of real database
    3. Returns a TestClient that makes requests to your FastAPI app
    4. All requests from this client use the test database
    
    🎓 WHY OVERRIDE DEPENDENCIES?
    ------------------------------
    - Your app uses get_db() to connect to the real database
    - Tests should use the test database (in-memory)
    - app.dependency_overrides tells FastAPI to substitute get_db with test_db
    - This is the official FastAPI testing pattern!
    
    🎓 HOW TO USE IN TESTS:
    -----------------------
    def test_example(client):  # pytest automatically injects the client
        response = client.get("/")
        assert response.status_code == 200
    
    Reference: https://fastapi.tiangolo.com/advanced/testing-dependencies/
    """
    # Override the get_db dependency to use our test database
    def override_get_db():
        try:
            yield test_db
        finally:
            pass  # Cleanup handled by test_db fixture
    
    app.dependency_overrides[get_db] = override_get_db
    
    # Create TestClient - makes HTTP requests to your app
    # Even though your app is async, TestClient is synchronous (easier to test)
    with TestClient(app) as test_client:
        yield test_client
    
    # Cleanup: Remove the override after test completes
    app.dependency_overrides.clear()
