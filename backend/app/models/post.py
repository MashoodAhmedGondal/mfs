# models/post.py
# Post table definition

from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from backend.app.database import Base


class Post(Base):
    __tablename__ = "posts"

    id = Column(Integer, primary_key=True, index=True)
    content = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
    user_id = Column(Integer, ForeignKey("users.id"))
    # group_id = Column(Integer, ForeignKey("groups.id"), nullable=True)

    # Relationships
    author = relationship("User", back_populates="posts")
    # group = relationship("Group", back_populates="posts")
