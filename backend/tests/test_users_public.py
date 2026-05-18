"""
Tests for public user endpoints (registration).

These tests verify user registration functionality including:
- Successful registration with all fields
- Registration without optional fields
- Duplicate email/username validation
- Password hashing security
"""

from datetime import datetime
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from backend.app.models.user import DBUser


# ============================================================================
# Test Data Helpers
# ============================================================================


def create_test_user_data(suffix: str | None = None) -> dict:
    """
    Create test user data with unique values.
    
    Args:
        suffix: Optional suffix to make values unique (e.g., timestamp)
    
    Returns:
        Dictionary with username, email, password, bio
    """
    if suffix is None:
        suffix = str(int(datetime.now().timestamp() * 1000000))  # Microsecond precision
    
    return {
        "username": f"testuser_{suffix}",
        "email": f"test_{suffix}@example.com",
        "password": "testPassword123",
        "bio": f"Test bio for user {suffix}"
    }


def create_user_via_api(client: TestClient, user_data: dict | None = None):
    """
    Create a user via the registration API.
    
    Args:
        client: FastAPI TestClient
        user_data: Optional user data dict. If None, generates unique data.
    
    Returns:
        Response object from POST /users/register
    """
    if user_data is None:
        user_data = create_test_user_data()
    
    return client.post("/users/register", json=user_data)


# ============================================================================
# Registration Tests
# ============================================================================


def test_register_with_all_fields(client: TestClient):
    """
    Test successful user registration with all fields including optional bio.
    
    Verifies:
    - 201 status code
    - Response contains id, username, email, bio, role
    - Password is NOT returned in response
    - Role defaults to "user"
    """
    user_data = create_test_user_data()
    response = create_user_via_api(client, user_data)
    
    # Assert successful creation
    assert response.status_code == 201
    
    # Assert response structure
    data = response.json()
    assert "id" in data
    assert data["username"] == user_data["username"]
    assert data["email"] == user_data["email"]
    assert data["bio"] == user_data["bio"]
    assert data["role"] == "user"
    
    # Security: Password must NOT be in response
    assert "password" not in data
    assert "hashed_password" not in data


def test_register_without_optional_bio(client: TestClient):
    """
    Test successful registration without optional bio field.
    
    Verifies:
    - 201 status code
    - Bio is null/None in response
    - Other fields are properly set
    """
    user_data = create_test_user_data()
    del user_data["bio"]  # Remove optional field
    
    response = create_user_via_api(client, user_data)
    
    assert response.status_code == 201
    
    data = response.json()
    assert data["bio"] is None
    assert data["username"] == user_data["username"]
    assert data["email"] == user_data["email"]
    assert data["role"] == "user"


def test_register_duplicate_email(client: TestClient):
    """
    Test that duplicate email registration is rejected.
    
    Verifies:
    - First registration succeeds
    - Second registration with same email (different username) fails with 400
    - Error message mentions "Email already registered"
    """
    # Create first user
    user_data_1 = create_test_user_data("first")
    response_1 = create_user_via_api(client, user_data_1)
    assert response_1.status_code == 201
    
    # Attempt to create second user with same email, different username
    user_data_2 = create_test_user_data("second")
    user_data_2["email"] = user_data_1["email"]  # Reuse email
    
    response_2 = create_user_via_api(client, user_data_2)
    
    assert response_2.status_code == 400
    data = response_2.json()
    assert "Email already registered" in data["detail"]


def test_register_duplicate_username(client: TestClient):
    """
    Test that duplicate username registration is rejected.
    
    Verifies:
    - First registration succeeds
    - Second registration with same username (different email) fails with 400
    - Error message mentions "Username already taken"
    """
    # Create first user
    user_data_1 = create_test_user_data("first")
    response_1 = create_user_via_api(client, user_data_1)
    assert response_1.status_code == 201
    
    # Attempt to create second user with same username, different email
    user_data_2 = create_test_user_data("second")
    user_data_2["username"] = user_data_1["username"]  # Reuse username
    
    response_2 = create_user_via_api(client, user_data_2)
    
    assert response_2.status_code == 400
    data = response_2.json()
    assert "Username already taken" in data["detail"]


def test_password_is_hashed_in_database(client: TestClient, test_db: Session):
    """
    Test that passwords are properly hashed using Argon2 before storing.
    
    Verifies:
    - Password is hashed in database (not stored as plaintext)
    - Hash format is Argon2id ($argon2id$...)
    - Hashed password differs from plaintext
    
    This test queries the database directly to inspect the hashed_password field.
    """
    user_data = create_test_user_data()
    plain_password = user_data["password"]
    
    # Create user via API
    response = create_user_via_api(client, user_data)
    assert response.status_code == 201
    
    user_id = response.json()["id"]
    
    # Query database directly to check password hash
    user_in_db = test_db.query(DBUser).filter(DBUser.id == user_id).first()
    
    assert user_in_db is not None
    assert user_in_db.hashed_password is not None
    
    # Verify Argon2 hash format
    assert user_in_db.hashed_password.startswith("$argon2id$")
    
    # Verify password is actually hashed (not plaintext)
    assert user_in_db.hashed_password != plain_password
