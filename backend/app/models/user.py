# models/user.py
# User table definition

from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime, timezone
from backend.app.database import Base


class DBUser(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    bio = Column(String, nullable=True)
    role = Column(String, default="user") # ⚠️`We're gonna define classes (future) for roles I guess`
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))  # Store in UTC for consistency

    # Relationships
    posts = relationship("DBPost", back_populates="author")
    sent_requests = relationship("DBFriendship", foreign_keys="DBFriendship.sender_id", back_populates="sender")
    received_requests = relationship("DBFriendship", foreign_keys="DBFriendship.receiver_id", back_populates="receiver")
    conversations_as_user1 = relationship("DBConversation", foreign_keys="DBConversation.user1_id", back_populates="user1")
    conversations_as_user2 = relationship("DBConversation", foreign_keys="DBConversation.user2_id", back_populates="user2")
    sent_messages = relationship("DBMessage", foreign_keys="DBMessage.sender_id", back_populates="sender")
    admin_of = relationship("DBGroup", back_populates="admin")
    group_memberships = relationship("DBGroupMember", back_populates="member")