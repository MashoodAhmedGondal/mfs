# main.py
# Entry point of the application

from fastapi import FastAPI
from database import engine, Base
from models import user, post, friend, group
from routers import users, posts, friends, groups, messages

app = FastAPI(
    title="Social Network API",
    description="Team 36-01 — Mashood, Furkan, Selim",
    version="1.0.0"
)

# Create all database tables
Base.metadata.create_all(bind=engine)

# Connect all routers
app.include_router(users.router)
app.include_router(posts.router)
app.include_router(friends.router)
app.include_router(groups.router)
app.include_router(messages.router)


@app.get("/")
def root():
    return {"message": "Welcome to the Social Network API! Go to /docs to see all endpoints."}

# Run with: uvicorn main:app --reload
