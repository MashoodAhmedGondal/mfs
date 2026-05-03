"""
🚀 FastAPI Application - Main Entry Point

� **SETUP INSTRUCTIONS:** See the README.md file in the project root!

🎯 Quick Start:
   1. Run `uv sync` from project root (fms/)
   2. Activate virtual environment (see README for your OS)
   3. Create .env file. Copy the example on the bottom of `.env.example` and fill in your values.
   4. Generate SECRET_KEY: `openssl rand -hex 32` and add to .env
   5. Run `fastapi dev` from project root
   6. Visit http://localhost:8000/docs

💡 Having trouble? Check README.md for detailed setup steps and troubleshooting!
"""

from fastapi import FastAPI
from backend.app.config import settings

# ==============================================================================
# 🎓 LEARNING: Creating the FastAPI App with Settings
# ==============================================================================
# Notice how we're using values from settings instead of hardcoding them!
# This makes our app flexible and configurable without changing code.
# ==============================================================================

app = FastAPI(
    title=settings.APP_NAME,
    debug=settings.DEBUG,
    # You can add more metadata from settings:
    # version="1.0.0",
    # description="Your API description",
)


# ==============================================================================
# ENDPOINTS
# ==============================================================================

# 🔔🔔🔔 You can delete these endpoints and start building yours.

@app.get("/")
def read_root():
    """
    Root endpoint - Returns basic info about the API.
    """
    return {
        "message": "Welcome to FSM API!",
        "app_name": settings.APP_NAME,
        "environment": settings.ENVIRONMENT,
        "debug_mode": settings.DEBUG,
        "docs": "/docs",
    }


@app.get("/config")
def get_config():
    """
    Configuration endpoint - Shows current settings (non-sensitive only!).
    
    🎓 LEARNING: Never expose SECRET_KEY or passwords in an endpoint!
    This is just for learning purposes.
    
    🎓 TRY THIS: Visit http://localhost:8000/config
    """
    return {
        "app_name": settings.APP_NAME,
        "environment": settings.ENVIRONMENT,
        "debug": settings.DEBUG,
        "database": settings.DATABASE_URL,
        "log_level": settings.LOG_LEVEL,
        # Notice: We DON'T expose SECRET_KEY!
    }


@app.get("/health")
def health_check():
    """
    Health check endpoint - Used by monitoring tools.
    
    🎓 LEARNING: In production, load balancers and monitoring systems
    call this endpoint to check if your app is running properly.
    """
    return {
        "status": "healthy",
        "environment": settings.ENVIRONMENT,
    }

