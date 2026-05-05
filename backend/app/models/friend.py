# models/friend.py
# Friendship table definition

from sqlalchemy import Column, Integer, DateTime, ForeignKey, CheckConstraint, UniqueConstraint, Index, Enum as SQLEnum, func
from sqlalchemy.orm import relationship, Session
from backend.app.database import Base
from enum import Enum


class FriendshipStatus(str, Enum):
    """Enum for friendship request status"""
    PENDING = "pending"
    ACCEPTED = "accepted"
    DENIED = "denied"
    BLOCKED = "blocked"


class Friendship(Base):
    __tablename__ = "friendships"

    id = Column(Integer, primary_key=True, index=True)
    sender_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    receiver_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    status = Column(SQLEnum(FriendshipStatus), default=FriendshipStatus.PENDING, nullable=False)
    # 🪲🪲🪲 DB time is not correct. It's 2 hours behind. Probably because of timezone issues.
    created_at = Column(DateTime, default=func.now(), nullable=False) # When friendship request was created
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now(), nullable=False) # When friendship request was last updated (status change)

    # SQLEnum is used to store the status as a string in the database, while allowing us to work with it as an enum in Python for better readability and type safety.
    # ℹ️ We use ondelete="CASCADE" to automatically delete friendships if a user is deleted, preventing orphaned records.
    # ⚠️ Note: UniqueConstraint prevents (A→B) duplicates, but NOT (A→B) + (B→A). Use check_existing_friendship() before creating.
    # onupdate=func.now() ensures updated_at is refreshed whenever the record is updated, allowing us to track when the status changes.

    # Relationships
    sender = relationship("User", foreign_keys=[sender_id], back_populates="sent_requests")
    receiver = relationship("User", foreign_keys=[receiver_id], back_populates="received_requests")

    # Constraints
    __table_args__ = (
        # Prevent self-friendship
        CheckConstraint('sender_id != receiver_id', name='prevent_self_friendship'),
        # Prevent duplicate friendships (bidirectional)
        UniqueConstraint('sender_id', 'receiver_id', name='unique_friendship'),
        # Composite indexes for common queries
        Index('idx_friendship_status_sender', 'status', 'sender_id'),
        Index('idx_friendship_status_receiver', 'status', 'receiver_id'),
    )

    def is_pending(self):
        """Check if friendship request is pending"""
        return self.status == FriendshipStatus.PENDING

    def is_accepted(self):
        """Check if friendship is accepted"""
        return self.status == FriendshipStatus.ACCEPTED

    def is_denied(self):
        """Check if friendship request is denied"""
        return self.status == FriendshipStatus.DENIED

    def is_blocked(self):
        """Check if friendship is blocked"""
        return self.status == FriendshipStatus.BLOCKED

    def can_transition_to(self, new_status: FriendshipStatus) -> bool:
        """Validate if status transition is allowed"""
        valid_transitions = {
            FriendshipStatus.PENDING: {FriendshipStatus.ACCEPTED, FriendshipStatus.DENIED, FriendshipStatus.BLOCKED},
            FriendshipStatus.ACCEPTED: {FriendshipStatus.BLOCKED},
            FriendshipStatus.DENIED: {FriendshipStatus.PENDING},  # Allow re-requesting
            FriendshipStatus.BLOCKED: set(),  # No transitions from blocked
        }
        # At runtime, self.status is the enum value, not the Column descriptor
        return new_status in valid_transitions.get(self.status, set())  # type: ignore[arg-type]

    @classmethod # classsmethod is used to define a method that belongs to the class rather than an instance of the class. It can be called on the class itself, without needing to create an instance. The first parameter of a class method is conventionally named cls, which refers to the class itself.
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

