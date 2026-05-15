# models/__init__.py
# Imports all models so SQLAlchemy registers them when creating tables

from backend.app.models.user import DBUser
from backend.app.models.post import DBPost
from backend.app.models.friend import DBFriendship
from backend.app.models.group import DBGroup, DBGroupMember
from backend.app.models.message import DBMessage, DBConversation
