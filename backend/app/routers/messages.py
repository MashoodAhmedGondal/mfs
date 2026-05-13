import json
from fastapi import APIRouter, WebSocket, WebSocketDisconnect, Depends, HTTPException, status
from sqlalchemy.orm import Session
import jwt
from jwt.exceptions import InvalidTokenError, DecodeError, ExpiredSignatureError

from backend.app.config import settings
from backend.app.auth import get_current_user
from backend.app.database import get_db, get_ws_db
from backend.app.db.db_message import (
    get_or_create_conversation,
    get_conversation_by_id,
    get_user_conversations,
    get_messages_by_conversation,
    create_message,
)
from backend.app.db.db_user import get_user_by_id

CurrentUser = Depends(get_current_user)

router = APIRouter(prefix="/messages", tags=["Messages"])


# ──────────────────────────────────────────
# ConnectionManager
# Manages the WebSocket connections of users
# who are online on the server.
# ──────────────────────────────────────────

class ConnectionManager:
    def __init__(self):
        # { user_id: WebSocket }
        self.active_connections: dict[int, WebSocket] = {}

    async def connect(self, user_id: int, websocket: WebSocket):
        # await websocket.accept()  # already accepted in def websocket_endpoint()
        self.active_connections[user_id] = websocket

    def disconnect(self, user_id: int):
        self.active_connections.pop(user_id, None)

    def is_online(self, user_id: int) -> bool:
        return user_id in self.active_connections

    async def send_to_user(self, user_id: int, data: dict):
        """Sends a JSON message to a specific user."""
        websocket = self.active_connections.get(user_id)
        if websocket:
            await websocket.send_json(data)


# A single manager instance is used throughout the application.
manager = ConnectionManager()


# ──────────────────────────────────────────
# WebSocket Endpoint
# ──────────────────────────────────────────

@router.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()  # First accept

    token = websocket.headers.get("Authorization")
    if not token or not token.startswith("Bearer "):
        await websocket.close(code=1008)
        return

    token = token.replace("Bearer ", "")

    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        user_id: int = int(payload.get("sub"))
    except (InvalidTokenError, DecodeError, ExpiredSignatureError, TypeError, ValueError):
        await websocket.close(code=1008)
        return

    with get_ws_db() as db:
        user = get_user_by_id(db, user_id)
    if not user:
        await websocket.close(code=1008)
        return
#
# @router.websocket("/ws/{user_id}")
# async def websocket_endpoint(websocket: WebSocket, user_id: int):
    await manager.connect(user_id, websocket)
    try:
        while True:
            raw = await websocket.receive_text()

            try:
                data = json.loads(raw)
                receiver_id: int = int(data["receiver_id"])
                content: str     = str(data["content"]).strip()

                if user_id == receiver_id:
                    await websocket.send_json({"event": "error", "detail": "receiver_id can not be same with your id"})
                    continue

                if not content:
                    await websocket.send_json({"event": "error", "detail": "Content can not be empty."})
                    continue

                with get_ws_db() as db:
                    conversation = get_or_create_conversation(db, user_id, receiver_id)
                    message = create_message(
                        db=db,
                        conversation_id=conversation.id,
                        sender_id=user_id,
                        content=content,
                    )

                    payload = {
                        "event":           "new_message",
                        "message_id":      message.id,
                        "conversation_id": conversation.id,
                        "sender_id":       user_id,
                        "receiver_id":     receiver_id, # conversation.user1_id if conversation.user1_id != user_id else conversation.user2_id,
                        "content":         message.content,
                        "created_at":      message.created_at.isoformat(),
                    }

                await manager.send_to_user(receiver_id, payload)
                await websocket.send_json({**payload, "event": "message_sent"})

            except WebSocketDisconnect:
                raise  # Send to the external except
            except Exception as e:
                # DB error, validation error, etc. - Notify the client without disconnecting
                await websocket.send_json({"event": "error", "detail": str(e)})

    except WebSocketDisconnect:
        manager.disconnect(user_id)


# ──────────────────────────────────────────
# REST Endpoints (for old messages)
# ──────────────────────────────────────────

@router.get("/conversations")
def list_conversations(db: Session = Depends(get_db), current_user = CurrentUser):
    """Lists all of the user's conversations."""
    conversations = get_user_conversations(db, current_user.id)
    return [
        {
            "id":         c.id,
            "user1_id":   c.user1_id,
            "user2_id":   c.user2_id,
            "created_at": c.created_at.isoformat(),
        }
        for c in conversations
    ]


@router.get("/conversations/{conversation_id}/messages")
def list_messages(
    conversation_id: int,
    skip:  int = 0,
    limit: int = 50,
    db:    Session = Depends(get_db),
    current_user = CurrentUser
):
    if not is_user_in_conversation(db, conversation_id, current_user.id):
        raise HTTPException(status_code=403, detail="You do not have permission to access this chat.")

    """Displays messages in a specific conversation in paginated view."""
    conversation = get_conversation_by_id(db, conversation_id)
    if not conversation:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Conversation not found.",
        )


    messages = get_messages_by_conversation(db, conversation_id, skip, limit)
    return [
        {
            "id":              m.id,
            "conversation_id": m.conversation_id,
            "sender_id":       m.sender_id,
            "content":         m.content,
            "created_at":      m.created_at.isoformat(),
        }
        for m in messages
    ]



def is_user_in_conversation(db: Session, conversation_id: int, user_id: int) -> bool:
    conversation = get_conversation_by_id(db, conversation_id)
    if not conversation:
        return False
    return user_id in (conversation.user1_id, conversation.user2_id)





########################################################################
# # routers/messages.py
# # Takes input from user → calls db function → returns response

# from fastapi import APIRouter, Depends
# from sqlalchemy.orm import Session
# from backend.app.database import get_db
# from backend.app.schemas.group import MessageCreate
# from backend.app.db import db_message

# router = APIRouter(prefix="/messages", tags=["Messages"])


# @router.post("/{receiver_id}", status_code=201)
# def send_message(receiver_id: int, message_data: MessageCreate, db: Session = Depends(get_db)):
#     # TODO: Add current_user dependency from auth
#     # TODO: Call db_message.send_message(db, message_data, current_user.id, receiver_id)
#     pass


# @router.get("/{friend_id}")
# def get_conversation(friend_id: int, db: Session = Depends(get_db)):
#     # TODO: Add current_user dependency from auth
#     # TODO: Call db_message.get_conversation(db, current_user.id, friend_id)
#     pass


# @router.delete("/{message_id}", status_code=204)
# def delete_message(message_id: int, db: Session = Depends(get_db)):
#     # TODO: Add current_user dependency from auth
#     # TODO: Call db_message.delete_message(db, message_id, current_user.id)
#     pass
