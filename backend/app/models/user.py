# models/user.py
# User table definition

from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from backend.app.database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    bio = Column(String, nullable=True)
    role = Column(String, default="user") # ⚠️`We're gonna define classes (future) for roles I guess`
    created_at = Column(DateTime, default=datetime.utcnow) # ⚠️ Solve the utcnow problem, it's deprecated.

    # Relationships
    posts = relationship("Post", back_populates="author")
    sent_requests = relationship("Friendship", foreign_keys="Friendship.sender_id", back_populates="sender")
    received_requests = relationship("Friendship", foreign_keys="Friendship.receiver_id", back_populates="receiver")
    conversations_as_user1 = relationship("Conversation", foreign_keys="Conversation.user1_id", back_populates="user1")
    conversations_as_user2 = relationship("Conversation", foreign_keys="Conversation.user2_id", back_populates="user2")
    sent_messages = relationship("Message", foreign_keys="Message.sender_id", back_populates="sender")
    # received_messages = relationship("Message", foreign_keys="Message.receiver_id", back_populates="receiver")
    admin_of = relationship("Group", back_populates="admin")
    group_memberships = relationship("GroupMember", back_populates="member")