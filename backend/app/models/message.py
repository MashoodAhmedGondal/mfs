from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime, timezone

from backend.app.database import Base


class DBConversation(Base):
    __tablename__ = "conversations"

    id = Column(Integer, primary_key=True, index=True)
    user1_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    user2_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))

    # Relationship
    user1 = relationship("DBUser", foreign_keys=[user1_id], back_populates="conversations_as_user1")
    user2 = relationship("DBUser", foreign_keys=[user2_id], back_populates="conversations_as_user2")
    messages = relationship("DBMessage", back_populates="conversation", order_by="DBMessage.created_at")



class DBMessage(Base):
    __tablename__ = "messages"

    id = Column(Integer, primary_key=True, index=True)
    conversation_id = Column(Integer, ForeignKey("conversations.id"), nullable=False)
    sender_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    content = Column(String, nullable=False)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))

    # Relationship
    conversation = relationship("DBConversation", back_populates="messages")
    sender = relationship("DBUser", foreign_keys=[sender_id])
