"""
Tests for protected user endpoints (authentication required).

These tests verify protected user functionality including:
- Authorization flows (missing/invalid/expired tokens)
- Profile updates (username, email, bio)
- Password changes
- User listing and retrieval
"""

import jwt
from datetime import datetime, timezone, timedelta
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from backend.app.config import settings
from backend.app.auth import create_access_token
from backend.app.models.user import DBUser

# Import test helpers from other test files
from backend.tests.test_users_public import create_test_user_data, create_user_via_api
from backend.tests.test_auth import login_user


# ============================================================================
# Helper Functions
# ============================================================================


def create_authenticated_user(client: TestClient):
    """
    Create a user and return authentication token.
    
    Args:
        client: FastAPI TestClient
    
    Returns:
        Tuple of (user_data dict, token string, user_id int)
    """
    user_data = create_test_user_data()
    register_response = create_user_via_api(client, user_data)
    assert register_response.status_code == 201
    
    user_id = register_response.json()["id"]
    
    login_response = login_user(client, user_data["username"], user_data["password"])
    assert login_response.status_code == 200
    
    token = login_response.json()["access_token"]
    
    return user_data, token, user_id


def make_authenticated_request(client: TestClient, method: str, url: str, token: str, **kwargs):
    """
    Make an authenticated HTTP request with Bearer token.
    
    Args:
        client: FastAPI TestClient
        method: HTTP method (get, post, patch, etc.)
        url: Request URL
        token: JWT token
        **kwargs: Additional arguments for request (json, data, etc.)
    
    Returns:
        Response object
    """
    headers = {"Authorization": f"Bearer {token}"}
    return getattr(client, method)(url, headers=headers, **kwargs)


# ============================================================================
# Phase 2: Authorization Tests
# ============================================================================


def test_protected_endpoint_without_token(client: TestClient):
    """
    Test accessing protected endpoint without authentication token returns 401.
    
    Verifies:
    - 401 status code
    - WWW-Authenticate: Bearer header present
    """
    response = client.get("/users/me/profile")
    
    assert response.status_code == 401
    assert "WWW-Authenticate" in response.headers
    assert response.headers["WWW-Authenticate"] == "Bearer"


def test_protected_endpoint_with_malformed_token(client: TestClient):
    """
    Test accessing protected endpoint with malformed token returns 401.
    
    Tests various invalid token formats.
    """
    malformed_tokens = [
        "Bearer invalid.jwt.token",
        "Bearer notajwt",
        "Bearer ",
        "invalid_format",
    ]
    
    for token in malformed_tokens:
        response = client.get(
            "/users/me/profile",
            headers={"Authorization": token}
        )
        
        assert response.status_code == 401, f"Failed for token: {token}"
        data = response.json()
        # FastAPI returns different error messages depending on token format
        assert data["detail"] in ["Could not validate credentials", "Not authenticated"]


def test_protected_endpoint_with_expired_token(client: TestClient, test_db: Session):
    """
    Test accessing protected endpoint with expired token returns 401.
    
    Verifies:
    - Expired tokens are rejected
    - Returns 401 with appropriate error message
    """
    # Create a user first
    user_data, _, user_id = create_authenticated_user(client)
    
    # Create an expired token (negative expiration time)
    expired_token = create_access_token(
        data={"sub": str(user_id)},
        expires_delta=timedelta(minutes=-5)
    )
    
    # Try to access protected endpoint with expired token
    response = client.get(
        "/users/me/profile",
        headers={"Authorization": f"Bearer {expired_token}"}
    )
    
    assert response.status_code == 401
    data = response.json()
    assert data["detail"] == "Could not validate credentials"


def test_protected_endpoint_with_invalid_signature(client: TestClient):
    """
    Test accessing protected endpoint with token signed with wrong secret returns 401.
    
    Verifies:
    - Tokens with invalid signatures are rejected
    - Security: Cannot forge tokens
    """
    # Create a token with a different secret key
    fake_token = jwt.encode(
        {"sub": "1", "exp": datetime.now(timezone.utc) + timedelta(minutes=30)},
        "wrong_secret_key_123",
        algorithm="HS256"
    )
    
    response = client.get(
        "/users/me/profile",
        headers={"Authorization": f"Bearer {fake_token}"}
    )
    
    assert response.status_code == 401
    data = response.json()
    assert data["detail"] == "Could not validate credentials"


# ============================================================================
# Phase 3: GET /users/all Tests
# ============================================================================


def test_get_all_users_success(client: TestClient):
    """
    Test retrieving all users from the database.
    
    Verifies:
    - Endpoint is public (no authentication required per team decision)
    - Returns list of all users
    - Each user has correct fields
    """
    # Create multiple users
    user1_data = create_test_user_data("user1")
    user2_data = create_test_user_data("user2")
    user3_data = create_test_user_data("user3")
    
    create_user_via_api(client, user1_data)
    create_user_via_api(client, user2_data)
    create_user_via_api(client, user3_data)
    
    # Get all users (no authentication required)
    response = client.get("/users/all")
    
    assert response.status_code == 200
    
    users = response.json()
    assert isinstance(users, list)
    assert len(users) == 3
    
    # Verify each user has required fields
    for user in users:
        assert "id" in user
        assert "username" in user
        assert "email" in user
        assert "role" in user
        assert "bio" in user
        assert user["role"] == "user"
        # Security: password must NOT be in response
        assert "password" not in user
        assert "hashed_password" not in user


# ============================================================================
# Phase 4: PATCH /users/me/profile Tests
# ============================================================================


def test_update_profile_username(client: TestClient):
    """
    Test updating username successfully.
    
    Verifies:
    - 200 status code
    - Username is updated
    - Other fields remain unchanged
    """
    user_data, token, user_id = create_authenticated_user(client)
    
    new_username = f"updated_{user_data['username']}"
    
    response = make_authenticated_request(
        client, "patch", "/users/me/profile", token,
        json={"username": new_username}
    )
    
    assert response.status_code == 200
    
    data = response.json()
    assert data["username"] == new_username
    assert data["email"] == user_data["email"]
    assert data["bio"] == user_data["bio"]


def test_update_profile_email(client: TestClient):
    """
    Test updating email successfully.
    """
    user_data, token, user_id = create_authenticated_user(client)
    
    new_email = f"updated_{user_data['email']}"
    
    response = make_authenticated_request(
        client, "patch", "/users/me/profile", token,
        json={"email": new_email}
    )
    
    assert response.status_code == 200
    
    data = response.json()
    assert data["email"] == new_email
    assert data["username"] == user_data["username"]


def test_update_profile_bio(client: TestClient):
    """
    Test updating bio successfully.
    """
    user_data, token, user_id = create_authenticated_user(client)
    
    new_bio = "This is my updated bio with new information"
    
    response = make_authenticated_request(
        client, "patch", "/users/me/profile", token,
        json={"bio": new_bio}
    )
    
    assert response.status_code == 200
    
    data = response.json()
    assert data["bio"] == new_bio
    assert data["username"] == user_data["username"]
    assert data["email"] == user_data["email"]


def test_update_profile_multiple_fields(client: TestClient):
    """
    Test updating multiple fields at once.
    
    Verifies:
    - All provided fields are updated
    - Partial updates work correctly
    """
    user_data, token, user_id = create_authenticated_user(client)
    
    updates = {
        "username": "completely_new_username",
        "email": "newemail@example.com",
        "bio": "Brand new bio"
    }
    
    response = make_authenticated_request(
        client, "patch", "/users/me/profile", token,
        json=updates
    )
    
    assert response.status_code == 200
    
    data = response.json()
    assert data["username"] == updates["username"]
    assert data["email"] == updates["email"]
    assert data["bio"] == updates["bio"]


def test_update_profile_partial(client: TestClient):
    """
    Test partial update (only one field) doesn't affect other fields.
    """
    user_data, token, user_id = create_authenticated_user(client)
    
    # Update only bio
    response = make_authenticated_request(
        client, "patch", "/users/me/profile", token,
        json={"bio": "Only bio changed"}
    )
    
    assert response.status_code == 200
    
    data = response.json()
    assert data["bio"] == "Only bio changed"
    # Original values should remain
    assert data["username"] == user_data["username"]
    assert data["email"] == user_data["email"]


def test_update_profile_duplicate_username(client: TestClient):
    """
    Test updating username to one that's already taken.
    
    Verifies:
    - Returns 400 error (business rule violation)
    - Error message indicates username is taken
    
    Note: This test expects validation in db_user.py.
    If this test fails, it indicates missing duplicate check in update_user().
    """
    # Create two users
    user1_data, token1, _ = create_authenticated_user(client)
    user2_data = create_test_user_data("user2")
    create_user_via_api(client, user2_data)
    
    # User 1 tries to change username to User 2's username
    response = make_authenticated_request(
        client, "patch", "/users/me/profile", token1,
        json={"username": user2_data["username"]}
    )
    
    # Expected: 400 with duplicate error
    # If this fails, db_user.update_user() needs duplicate validation
    assert response.status_code == 400
    data = response.json()
    assert "already" in data["detail"].lower() or "taken" in data["detail"].lower()


def test_update_profile_duplicate_email(client: TestClient):
    """
    Test updating email to one that's already taken.
    
    Note: This test expects validation in db_user.py.
    If this test fails, it indicates missing duplicate check in update_user().
    """
    # Create two users
    user1_data, token1, _ = create_authenticated_user(client)
    user2_data = create_test_user_data("user2")
    create_user_via_api(client, user2_data)
    
    # User 1 tries to change email to User 2's email
    response = make_authenticated_request(
        client, "patch", "/users/me/profile", token1,
        json={"email": user2_data["email"]}
    )
    
    # Expected: 400 with duplicate error
    # If this fails, db_user.update_user() needs duplicate validation
    assert response.status_code == 400
    data = response.json()
    assert "already" in data["detail"].lower() or "taken" in data["detail"].lower()


def test_update_profile_empty_username(client: TestClient):
    """
    Test updating username to empty string is rejected.
    
    Verifies:
    - 422 validation error (Pydantic validator catches this)
    - Empty strings and whitespace-only strings are rejected
    """
    user_data, token, user_id = create_authenticated_user(client)
    
    # Try empty string
    response = make_authenticated_request(
        client, "patch", "/users/me/profile", token,
        json={"username": ""}
    )
    
    # Pydantic Field(min_length=1) should catch this
    assert response.status_code == 422
    
    # Try whitespace-only string
    response = make_authenticated_request(
        client, "patch", "/users/me/profile", token,
        json={"username": "   "}
    )
    
    # field_validator should catch this
    assert response.status_code == 422


# ============================================================================
# Phase 5: PATCH /users/change/password Tests
# ============================================================================


def test_change_password_success(client: TestClient):
    """
    Test changing password successfully.
    
    Verifies:
    - Password change succeeds with correct old password
    - Can login with new password
    - Cannot login with old password
    """
    user_data, token, user_id = create_authenticated_user(client)
    
    new_password = "newSecurePassword456"
    
    # Change password
    response = make_authenticated_request(
        client, "patch", "/users/change/password", token,
        json={
            "old_password": user_data["password"],
            "new_password": new_password
        }
    )
    
    assert response.status_code == 200
    data = response.json()
    assert data["message"] == "Password Updated Successfully"
    
    # Verify can login with new password
    login_response = login_user(client, user_data["username"], new_password)
    assert login_response.status_code == 200
    
    # Verify cannot login with old password
    old_login_response = login_user(client, user_data["username"], user_data["password"])
    assert old_login_response.status_code == 401


def test_change_password_wrong_old_password(client: TestClient):
    """
    Test changing password with incorrect old password fails.
    
    Verifies:
    - Returns 400 error
    - Error message indicates incorrect password
    """
    user_data, token, user_id = create_authenticated_user(client)
    
    response = make_authenticated_request(
        client, "patch", "/users/change/password", token,
        json={
            "old_password": "wrongOldPassword123",
            "new_password": "newPassword456"
        }
    )
    
    assert response.status_code == 400
    data = response.json()
    assert "incorrect" in data["detail"].lower() or "password" in data["detail"].lower()


def test_change_password_too_short(client: TestClient):
    """
    Test changing password to one that's too short.
    
    Verifies:
    - Returns 422 validation error
    - Pydantic Field(min_length=8) enforces password length
    """
    user_data, token, user_id = create_authenticated_user(client)
    
    response = make_authenticated_request(
        client, "patch", "/users/change/password", token,
        json={
            "old_password": user_data["password"],
            "new_password": "short"  # Only 5 characters
        }
    )
    
    # Pydantic Field(min_length=8) should catch this
    assert response.status_code == 422


def test_change_password_jwt_remains_valid(client: TestClient):
    """
    Test that JWT token remains valid after password change.
    
    Note: This documents JWT stateless behavior.
    JWT tokens continue working after password change because they're stateless.
    For token invalidation, implement refresh tokens or token blacklist.
    """
    user_data, token, user_id = create_authenticated_user(client)
    
    # Change password
    response = make_authenticated_request(
        client, "patch", "/users/change/password", token,
        json={
            "old_password": user_data["password"],
            "new_password": "newPassword789"
        }
    )
    
    assert response.status_code == 200
    
    # Old token should still work (JWT is stateless)
    profile_response = make_authenticated_request(
        client, "get", "/users/me/profile", token
    )
    
    assert profile_response.status_code == 200
    # This is expected behavior for stateless JWT
    # If token invalidation is needed, implement refresh tokens


# ============================================================================
# Phase 6: GET /users/{user_id} Tests
# ============================================================================


def test_get_user_by_id_success(client: TestClient):
    """
    Test retrieving specific user by ID.
    
    Verifies:
    - 200 status code
    - Returns correct user data
    - Endpoint is public (no authentication required)
    """
    user_data = create_test_user_data()
    register_response = create_user_via_api(client, user_data)
    assert register_response.status_code == 201
    
    user_id = register_response.json()["id"]
    
    # Get user by ID (no authentication)
    response = client.get(f"/users/{user_id}")
    
    assert response.status_code == 200
    
    data = response.json()
    assert data["id"] == user_id
    assert data["username"] == user_data["username"]
    assert data["email"] == user_data["email"]
    assert data["bio"] == user_data["bio"]
    assert data["role"] == "user"


def test_get_user_by_id_not_found(client: TestClient):
    """
    Test retrieving non-existent user returns 404.
    
    Verifies:
    - 404 status code
    - Error message indicates user not found
    """
    response = client.get("/users/99999")
    
    assert response.status_code == 404
    data = response.json()
    assert "not found" in data["detail"].lower()
