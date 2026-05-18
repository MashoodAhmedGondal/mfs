# models/__init__.py
# Imports all models so SQLAlchemy registers them when creating tables

from backend.app.models.user import User
from backend.app.models.post import Post
from backend.app.models.friend import Friendship
from backend.app.models.group import Group, GroupMember
from backend.app.models.message import Conversation, Message
