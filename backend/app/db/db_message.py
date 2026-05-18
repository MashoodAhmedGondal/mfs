from sqlalchemy.orm import Session
from sqlalchemy import or_, and_

from backend.app.models.message import Conversation, Message


# ──────────────────────────────────────────
# Conversation operations
# ──────────────────────────────────────────

def get_conversation(db: Session, user1_id: int, user2_id: int) -> Conversation | None:
    """
    Returns the current conversation between two users.
    The order of user1/user2 does not matter; it checks both combinations.
    """
    return (
        db.query(Conversation)
        .filter(
            or_(
                and_(
                    Conversation.user1_id == user1_id,
                    Conversation.user2_id == user2_id,
                ),
                and_(
                    Conversation.user1_id == user2_id,
                    Conversation.user2_id == user1_id,
                ),
            )
        )
        .first()
    )


def get_or_create_conversation(db: Session, user1_id: int, user2_id: int) -> Conversation:
    """
    If there is an existing conversation between the two users, it returns it; otherwise, it creates one.
    This is used to automatically open a conversation when the first message is sent.
    """
    conversation = get_conversation(db, user1_id, user2_id)

    if not conversation:
        conversation = Conversation(user1_id=user1_id, user2_id=user2_id)
        db.add(conversation)
        db.commit()
        db.refresh(conversation)

    return conversation


def get_conversation_by_id(db: Session, conversation_id: int) -> Conversation | None:
    return db.query(Conversation).filter(Conversation.id == conversation_id).first()


def get_user_conversations(db: Session, user_id: int) -> list[Conversation]:
    """Returns all conversations the user is part of."""
    return (
        db.query(Conversation)
        .filter(
            or_(
                Conversation.user1_id == user_id,
                Conversation.user2_id == user_id,
            )
        )
        .order_by(Conversation.created_at.desc())
        .all()
    )


# ──────────────────────────────────────────
# Message operations
# ──────────────────────────────────────────

def create_message(
        db: Session,
        conversation_id: int,
        sender_id: int,
        content: str,
) -> Message:
    """Creates a new message and saves it to the database."""
    message = Message(
        conversation_id=conversation_id,
        sender_id=sender_id,
        content=content,
    )
    db.add(message)
    db.commit()
    db.refresh(message)
    return message


def get_messages_by_conversation(
        db: Session,
        conversation_id: int,
        skip: int = 0,
        limit: int = 50,
) -> list[Message]:
    """
    Displays messages in a specific conversation in paginated view.
    By default, the last 50 messages are displayed in order from oldest to newest.
    """
    return (
        db.query(Message)
        .filter(Message.conversation_id == conversation_id)
        .order_by(Message.created_at.asc())
        .offset(skip)
        .limit(limit)
        .all()
    )
