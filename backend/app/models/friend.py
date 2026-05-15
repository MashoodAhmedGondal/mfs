# models/friend.py
# Friendship table definition

from sqlalchemy import Column, Integer, DateTime, ForeignKey, CheckConstraint, UniqueConstraint, Index, Enum as SQLEnum
from sqlalchemy.orm import relationship, Session
from backend.app.database import Base
from datetime import datetime, timezone
from enum import Enum


class FriendshipStatus(str, Enum):
    """Enum for friendship request status"""
    PENDING = "pending"
    ACCEPTED = "accepted"
    DENIED = "denied"


class DBFriendship(Base):
    __tablename__ = "friendships"

    id = Column(Integer, primary_key=True, index=True)
    sender_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    receiver_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    status = Column(SQLEnum(FriendshipStatus), default=FriendshipStatus.PENDING, nullable=False)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)  # When friendship request was created
    updated_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc), nullable=False)  # When friendship request was last updated (status change)


    # Relationships
    sender = relationship("DBUser", foreign_keys=[sender_id], back_populates="sent_requests")
    receiver = relationship("DBUser", foreign_keys=[receiver_id], back_populates="received_requests")


    def is_pending(self):
        """Check if friendship request is pending"""
        return self.status == FriendshipStatus.PENDING

    def is_accepted(self):
        """Check if friendship is accepted"""
        return self.status == FriendshipStatus.ACCEPTED

    def is_denied(self):
        """Check if friendship request is denied"""
        return self.status == FriendshipStatus.DENIED

    # def is_blocked(self):
    #     """Check if friendship is blocked"""
    #     return self.status == FriendshipStatus.BLOCKED

    @classmethod
    def check_existing_friendship(cls, db: Session, user1_id: int, user2_id: int):
        """Check if friendship exists in either direction (user1→user2 OR user2→user1)"""
        return db.query(cls).filter(
            ((cls.sender_id == user1_id) & (cls.receiver_id == user2_id)) |
            ((cls.sender_id == user2_id) & (cls.receiver_id == user1_id))
        ).first()

    def __repr__(self) -> str:
        return f"<Friendship(id={self.id}, sender={self.sender_id}, receiver={self.receiver_id}, status={self.status.value})>"

# FUTURE IMPROVEMENTS:
# - Unfriend functionality: Allow users to remove friends, which would delete the friendship record.
# - Elaborate re-requesting logic

