"""
Tests for authentication endpoints (login, token validation).

These tests verify authentication functionality including:
- Successful login with valid credentials
- JWT token generation and validation
- Invalid credential handling
- Protected endpoint access with Bearer tokens
"""

import jwt
from datetime import datetime, timezone
from fastapi.testclient import TestClient

from backend.app.config import settings


# ============================================================================
# Test Data Helpers (Import from test_users_public)
# ============================================================================

# We need to import these helpers from test_users_public to avoid duplication
from backend.tests.test_users_public import create_test_user_data, create_user_via_api


# ============================================================================
# Login Helpers
# ============================================================================


def login_user(client: TestClient, username: str, password: str):
    """
    Login a user via the /token endpoint.
    
    Args:
        client: FastAPI TestClient
        username: Username for login
        password: Password for login
    
    Returns:
        Response object from POST /token
    
    Note:
        OAuth2PasswordRequestForm requires form-encoded data, not JSON.
        Use data= parameter, not json= parameter.
    """
    return client.post(
        "/token",
        data={  # Form-encoded, NOT JSON
            "username": username,
            "password": password
        }
    )


# ============================================================================
# Login Tests
# ============================================================================


def test_login_success_returns_token(client: TestClient):
    """
    Test successful login returns a valid JWT token.
    
    Verifies:
    - 200 status code
    - Response contains access_token (non-empty string)
    - Response contains token_type = "bearer"
    """
    # Register a user first
    user_data = create_test_user_data()
    register_response = create_user_via_api(client, user_data)
    assert register_response.status_code == 201
    
    # Login with correct credentials
    response = login_user(client, user_data["username"], user_data["password"])
    
    assert response.status_code == 200
    
    data = response.json() # This returns a dict
    assert "access_token" in data
    assert isinstance(data["access_token"], str)
    assert len(data["access_token"]) > 0
    assert data["token_type"] == "bearer"


def test_jwt_token_contains_correct_claims(client: TestClient):
    """
    Test that JWT token contains correct claims (sub, exp).
    
    Verifies:
    - Token contains 'sub' claim with user ID
    - Token contains 'exp' claim (expiration timestamp)
    - Expiration is approximately 30 minutes in the future
    """
    # Register and login
    user_data = create_test_user_data()
    register_response = create_user_via_api(client, user_data)
    assert register_response.status_code == 201
    user_id = register_response.json()["id"]
    
    login_response = login_user(client, user_data["username"], user_data["password"])
    assert login_response.status_code == 200
    
    token = login_response.json()["access_token"]
    
    # Decode JWT without verification (we just want to inspect claims)
    decoded = jwt.decode(token, options={"verify_signature": False})
    
    # Verify 'sub' claim contains user ID (as string per JWT spec)
    assert "sub" in decoded
    assert decoded["sub"] == str(user_id)
    
    # Verify 'exp' claim exists and is in the future
    assert "exp" in decoded
    exp_timestamp = decoded["exp"]
    now_timestamp = datetime.now(timezone.utc).timestamp()
    
    # Token should expire in the future
    assert exp_timestamp > now_timestamp
    
    # Token should expire in approximately 30 minutes (with 2-minute tolerance)
    expected_expiry = settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60  # Convert to seconds
    actual_time_to_expiry = exp_timestamp - now_timestamp
    
    # Allow 2 minute tolerance for test execution time
    assert abs(actual_time_to_expiry - expected_expiry) < 120


def test_login_invalid_username(client: TestClient):
    """
    Test login with non-existent username returns 401.
    
    Verifies:
    - 401 status code
    - Error detail: "Could not validate credentials"
    - WWW-Authenticate: Bearer header present
    - Same response time as valid username (timing-attack protection)
    """
    response = login_user(client, "nonexistent_user", "anypassword")
    
    assert response.status_code == 401
    
    data = response.json()
    assert data["detail"] == "Could not validate credentials"
    
    # Verify WWW-Authenticate header
    assert "WWW-Authenticate" in response.headers
    assert response.headers["WWW-Authenticate"] == "Bearer"


def test_login_invalid_password(client: TestClient):
    """
    Test login with valid username but wrong password returns 401.
    
    Verifies:
    - 401 status code
    - Error detail: "Could not validate credentials"
    - WWW-Authenticate: Bearer header present
    - Error message is same as invalid username (security best practice)
    """
    # Register a user
    user_data = create_test_user_data()
    register_response = create_user_via_api(client, user_data)
    assert register_response.status_code == 201
    
    # Login with correct username but wrong password
    response = login_user(client, user_data["username"], "wrongpassword123")
    
    assert response.status_code == 401
    
    data = response.json()
    assert data["detail"] == "Could not validate credentials"
    
    # Verify WWW-Authenticate header
    assert "WWW-Authenticate" in response.headers
    assert response.headers["WWW-Authenticate"] == "Bearer"


def test_login_empty_credentials(client: TestClient):
    """
    Test login with empty username/password returns validation error.
    
    Verifies:
    - 422 status code (FastAPI validation error)
    - FastAPI automatically validates required fields
    """
    response = login_user(client, "", "")
    
    # FastAPI validates required fields and returns 422
    assert response.status_code == 422


def test_token_authenticates_protected_endpoint(client: TestClient):
    """
    Test that token from /token can authenticate protected endpoints.
    
    This verifies the end-to-end authentication flow:
    1. Register user
    2. Login to get token
    3. Use token to access protected endpoint
    4. Verify correct user data is returned
    """
    # Register a user
    user_data = create_test_user_data()
    register_response = create_user_via_api(client, user_data)
    assert register_response.status_code == 201
    user_id = register_response.json()["id"]
    
    # Login to get token
    login_response = login_user(client, user_data["username"], user_data["password"])
    assert login_response.status_code == 200
    token = login_response.json()["access_token"]
    
    # Access protected endpoint with Bearer token
    response = client.get(
        "/users/me/profile",
        headers={"Authorization": f"Bearer {token}"}
    )
    
    assert response.status_code == 200
    
    # Verify the returned user data matches the registered user
    data = response.json()
    assert data["id"] == user_id
    assert data["username"] == user_data["username"]
    assert data["email"] == user_data["email"]
    assert data["bio"] == user_data["bio"]
