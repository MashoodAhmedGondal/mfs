"""
🔧 Application Configuration Module

This module loads and validates environment variables from the .env file.

📚 LEARNING NOTES:
====================

What is this doing?
-------------------
1. When your app starts, this reads the .env file
2. It validates each variable (e.g., PORT must be a number)
3. It provides type-safe access to settings throughout your app

Why use a class?
----------------
- Type hints: Your IDE knows PORT is an int, not a string
- Validation: If DATABASE_URL is missing, the app won't start (fail fast!)
- Centralized: All configuration in one place
- Easy testing: You can override values for tests

How to use this?
----------------
In any file:
    from backend.app.config import settings
    
    print(settings.APP_NAME)      # Access the app name
    print(settings.DATABASE_URL)   # Access the database URL
    print(settings.is_development) # Check if we're in dev mode
"""

from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Literal


class Settings(BaseSettings):
    """
    Application settings loaded from environment variables.
    
    🎓 BEGINNER EXPLANATION:
    This class represents all the configuration your app needs.
    Each attribute corresponds to a variable in your .env file.
    
    Pydantic automatically:
    - Reads the .env file
    - Converts strings to the right type (e.g., "8000" → 8000)
    - Validates the values
    - Raises an error if required values are missing
    """
    
    # -------------------------------------------------------------------------
    # Application Settings
    # -------------------------------------------------------------------------
    APP_NAME: str = "FSM"
    """The application name (used in docs, logs, etc.)"""
    
    ENVIRONMENT: Literal["development", "testing", "production"] = "development"
    """
    The current environment mode.
    
    🎓 NOTE: Literal means it MUST be one of these three values.
    If someone sets ENVIRONMENT=staging, Pydantic will raise an error!
    """

    ALGORITHM: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int

    SECRET_KEY: str
    """
    Secret key for cryptographic operations.
    
    🎓 NOTE: No default value = REQUIRED. The app won't start without it!
    Generate with: openssl rand -hex 32
    """
    
    DEBUG: bool = False
    """
    Enable debug mode?
    
    🎓 NOTE: Pydantic automatically converts string "True"/"False" to bool.
    Values like "true", "1", "yes" also work!
    """
    
    # -------------------------------------------------------------------------
    # Server Settings
    # -------------------------------------------------------------------------
    HOST: str = "0.0.0.0"
    """Host to bind the server to (0.0.0.0 = all network interfaces)"""
    
    PORT: int = 8000
    """
    Port number for the server.
    
    🎓 NOTE: This will automatically be converted from string to int!
    If .env has PORT=abc, Pydantic will raise a validation error.
    """
    
    # -------------------------------------------------------------------------
    # Database Settings
    # -------------------------------------------------------------------------
    DATABASE_URL: str = "sqlite:///./dev1.db"
    """
    Database connection string.
    
    Examples:
    - SQLite: sqlite:///./dev1.db
    - PostgreSQL: postgresql://user:pass@localhost:5432/dbname
    - MySQL: mysql://user:pass@localhost:3306/dbname
    """
    
    # -------------------------------------------------------------------------
    # Logging
    # -------------------------------------------------------------------------
    LOG_LEVEL: Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"] = "INFO"
    """
    Logging verbosity level.
    
    - DEBUG: Everything (very detailed, use in development)
    - INFO: Normal operations (use in production)
    - WARNING: Something unexpected but not breaking
    - ERROR: Something broke
    - CRITICAL: The app is dying
    """
    
    # -------------------------------------------------------------------------
    # Configuration for Pydantic Settings
    # -------------------------------------------------------------------------
    model_config = SettingsConfigDict(
        env_file=".env",           # Load from .env file
        env_file_encoding="utf-8", # File encoding
        case_sensitive=False,       # APP_NAME and app_name both work
        extra="ignore",            # Ignore extra variables in .env
    )
    
    # -------------------------------------------------------------------------
    # Helper Properties (Computed Values)
    # -------------------------------------------------------------------------
    @property
    def is_development(self) -> bool:
        """Check if we're in development mode."""
        return self.ENVIRONMENT == "development"
    
    @property
    def is_production(self) -> bool:
        """Check if we're in production mode."""
        return self.ENVIRONMENT == "production"
    
    @property
    def is_testing(self) -> bool:
        """Check if we're in testing mode."""
        return self.ENVIRONMENT == "testing"


# ==============================================================================
# GLOBAL SETTINGS INSTANCE
# ==============================================================================
# 🎓 LEARNING NOTE:
# We create ONE instance of Settings when the app starts.
# This instance is imported and used throughout the app.
# 
# Why only one instance?
# - Efficiency: Only reads .env once
# - Consistency: Everyone sees the same values
# - Simplicity: Just import and use
# ==============================================================================

settings = Settings()

# When this module is imported, it will:
# 1. Read the .env file
# 2. Create a Settings instance
# 3. Validate all values
# 4. Raise an error if anything is wrong (missing required vars, wrong types, etc.)


# ==============================================================================
# USAGE EXAMPLES
# ==============================================================================
if __name__ == "__main__":
    """
    Run this file directly (from the project root: uv run backend/app/config.py) to test your configuration:
    Or: uv run -m backend.app.config
    """
    print("=" * 70)
    print("🔧 APPLICATION CONFIGURATION")
    print("=" * 70)
    print(f"App Name:       {settings.APP_NAME}")
    print(f"Environment:    {settings.ENVIRONMENT}")
    print(f"Debug Mode:     {settings.DEBUG}")
    print(f"Host:Port:      {settings.HOST}:{settings.PORT}")
    print(f"Database:       {settings.DATABASE_URL}")
    print(f"Log Level:      {settings.LOG_LEVEL}")
    print(f"Secret Key:     {'*' * 20} (hidden)")
    print(f"Algorithm:      {settings.ALGORITHM}")
    print("=" * 70)
    print("✅ Configuration loaded successfully!")
    print("=" * 70)
