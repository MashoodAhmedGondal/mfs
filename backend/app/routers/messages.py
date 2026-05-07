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
