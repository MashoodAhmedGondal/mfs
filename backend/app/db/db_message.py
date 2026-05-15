from sqlalchemy.orm import Session
from sqlalchemy import or_, and_

from backend.app.models.message import DBConversation, DBMessage


# ──────────────────────────────────────────
# Conversation operations
# ──────────────────────────────────────────

def get_conversation(db: Session, user1_id: int, user2_id: int) -> DBConversation | None:
    """
    Returns the current conversation between two users.
    The order of user1/user2 does not matter; it checks both combinations.
    """
    return (
        db.query(DBConversation)
        .filter(
            or_(
                and_(
                    DBConversation.user1_id == user1_id,
                    DBConversation.user2_id == user2_id,
                ),
                and_(
                    DBConversation.user1_id == user2_id,
                    DBConversation.user2_id == user1_id,
                ),
            )
        )
        .first()
    )


def get_or_create_conversation(db: Session, user1_id: int, user2_id: int) -> DBConversation:
    """
    If there is an existing conversation between the two users, it returns it; otherwise, it creates one.
    This is used to automatically open a conversation when the first message is sent.
    """
    conversation = get_conversation(db, user1_id, user2_id)

    if not conversation:
        conversation = DBConversation(user1_id=user1_id, user2_id=user2_id)
        db.add(conversation)
        db.commit()
        db.refresh(conversation)

    return conversation


def get_conversation_by_id(db: Session, conversation_id: int) -> DBConversation | None:
    return db.query(DBConversation).filter(DBConversation.id == conversation_id).first()


def get_user_conversations(db: Session, user_id: int) -> list[DBConversation]:
    """Returns all conversations the user is part of."""
    return (
        db.query(DBConversation)
        .filter(
            or_(
                DBConversation.user1_id == user_id,
                DBConversation.user2_id == user_id,
            )
        )
        .order_by(DBConversation.created_at.desc())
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
) -> DBMessage:
    """Creates a new message and saves it to the database."""
    message = DBMessage(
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
) -> list[DBMessage]:
    """
    Displays messages in a specific conversation in paginated view.
    By default, the last 50 messages are displayed in order from oldest to newest.
    """
    return (
        db.query(DBMessage)
        .filter(DBMessage.conversation_id == conversation_id)
        .order_by(DBMessage.created_at.asc())
        .offset(skip)
        .limit(limit)
        .all()
    )
