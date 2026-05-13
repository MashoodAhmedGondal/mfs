"""
Tests for Main Application Endpoints

Tests the root endpoints defined in backend/app/main.py.

🎓 LEARNING NOTES:
==================

Test File Naming:
-----------------
- Must start with "test_" or end with "_test.py"
- Pytest uses this pattern for test discovery
- Example: test_main.py, test_users.py, test_auth.py

Test Function Naming:
---------------------
- Must start with "test_"
- Pytest only runs functions that match this pattern
- Example: test_read_root(), test_login(), test_create_user()

Fixtures as Parameters:
-----------------------
When you add a fixture name as a parameter, pytest automatically calls
that fixture and passes the result to your test:

    def test_example(client):  # <- "client" fixture from conftest.py
        response = client.get("/")  # <- use the TestClient here

Reference: https://docs.pytest.org/en/latest/explanation/goodpractices.html
"""

from fastapi.testclient import TestClient

from backend.app.config import settings


def test_read_root(client: TestClient):
    """
    Test GET / endpoint returns correct application info.
    
    🎓 WHAT THIS TESTS:
    -------------------
    - Endpoint is accessible (status code 200)
    - Response contains all expected fields
    - Values match configuration from .env and config.py
    
    🎓 WHY TEST THIS:
    -----------------
    - Validates basic app setup works
    - Ensures endpoint doesn't break after refactoring
    - Documents expected API behavior
    - Serves as a "smoke test" - if this fails, something is very wrong!
    
    🎓 ASSERTION PATTERNS:
    ----------------------
    assert condition, "error message"
    
    Common patterns:
    - assert response.status_code == 200
    - assert "key" in data
    - assert data["key"] == expected_value
    
    🎓 TESTING WITH SETTINGS:
    -------------------------
    Instead of hardcoding expected values, we import settings to test against
    the actual configuration. This makes tests more maintainable - if settings
    change, tests still pass as long as the endpoint returns what's configured.
    
    Reference: https://docs.pytest.org/en/latest/how-to/assert.html
    """
    # Make GET request to root endpoint
    # TestClient handles all the FastAPI/ASGI complexity for us
    response = client.get("/")
    
    # Assert response status code is 200 OK
    assert response.status_code == 200, f"Expected 200, got {response.status_code}"
    
    # Parse JSON response
    data = response.json()
    
    # Assert all expected fields are present
    assert "message" in data, "Response missing 'message' field"
    assert "app_name" in data, "Response missing 'app_name' field"
    assert "environment" in data, "Response missing 'environment' field"
    assert "debug_mode" in data, "Response missing 'debug_mode' field"
    assert "docs" in data, "Response missing 'docs' field"
    
    # Assert specific values match configuration from settings
    # Using settings directly makes tests more maintainable
    assert data["app_name"] == settings.APP_NAME, \
        f"Expected app_name='{settings.APP_NAME}', got '{data['app_name']}'"
    assert data["environment"] == settings.ENVIRONMENT, \
        f"Expected environment='{settings.ENVIRONMENT}', got '{data['environment']}'"
    assert data["debug_mode"] == settings.DEBUG, \
        f"Expected debug_mode={settings.DEBUG}, got {data['debug_mode']}"
    assert data["docs"] == "/docs", f"Expected docs='/docs', got '{data['docs']}'"
    
    # Assert message field exists and is a string (don't test exact content as it might change)
    assert isinstance(data["message"], str), "Message should be a string"
    assert len(data["message"]) > 0, "Message should not be empty"
