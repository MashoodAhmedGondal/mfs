# # db/db_message.py
# # All database functions for Message
# # These are called by routers/messages.py

# from sqlalchemy.orm import Session
# from backend.app.models.group import Message
# from backend.app.schemas.group import MessageCreate


# # ─────────────────────────────────────────────
# # CREATE
# # ─────────────────────────────────────────────

# def send_message(db: Session, request: MessageCreate, sender_id: int, receiver_id: int):
#     # TODO: Check receiver user exists → raise 404 if not
#     # TODO: Check sender and receiver are friends → raise 403 if not
#     # TODO: Create new Message object
#     # TODO: db.add → db.commit → db.refresh
#     # TODO: return new message
#     pass


# # ─────────────────────────────────────────────
# # READ
# # ─────────────────────────────────────────────

# def get_conversation(db: Session, user1_id: int, user2_id: int):
#     # TODO: Check they are friends → raise 403 if not
#     # TODO: Get all messages where:
#     #         (sender_id == user1 AND receiver_id == user2)
#     #         OR
#     #         (sender_id == user2 AND receiver_id == user1)
#     # TODO: Order by sent_at ascending (oldest first like a real chat)
#     # TODO: return list of messages
#     pass


# # ─────────────────────────────────────────────
# # DELETE
# # ─────────────────────────────────────────────

# def delete_message(db: Session, message_id: int, current_user_id: int):
#     # TODO: Find message by ID → raise 404 if not found
#     # TODO: Check sender_id == current_user_id → raise 403 if not
#     # TODO: db.delete → db.commit
#     pass
