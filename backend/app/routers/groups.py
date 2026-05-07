# # routers/groups.py
# # Takes input from user → calls db function → returns response

# from fastapi import APIRouter, Depends
# from sqlalchemy.orm import Session
# from backend.app.database import get_db
# from backend.app.schemas.group import GroupCreate, GroupUpdate
# from backend.app.db import db_group

# router = APIRouter(prefix="/groups", tags=["Groups"])


# @router.post("/", status_code=201)
# def create_group(group_data: GroupCreate, db: Session = Depends(get_db)):
#     # TODO: Add current_user dependency from auth
#     # TODO: Call db_group.create_group(db, group_data, current_user.id)
#     pass


# @router.post("/{group_id}/join", status_code=201)
# def join_group(group_id: int, db: Session = Depends(get_db)):
#     # TODO: Add current_user dependency from auth
#     # TODO: Call db_group.join_group(db, group_id, current_user.id)
#     pass


# @router.get("/")
# def get_all_groups(db: Session = Depends(get_db)):
#     # TODO: Call db_group.get_all_groups(db)
#     return db_group.get_all_groups(db)


# @router.get("/{group_id}/members")
# def get_group_members(group_id: int, db: Session = Depends(get_db)):
#     # TODO: Call db_group.get_group_members(db, group_id)
#     return db_group.get_group_members(db, group_id)


# @router.put("/{group_id}")
# def update_group(group_id: int, update_data: GroupUpdate, db: Session = Depends(get_db)):
#     # TODO: Add current_user dependency from auth
#     # TODO: Call db_group.update_group(db, group_id, update_data, current_user.id)
#     pass


# @router.delete("/{group_id}/members/{user_id}", status_code=204)
# def remove_member(group_id: int, user_id: int, db: Session = Depends(get_db)):
#     # TODO: Add current_user dependency from auth
#     # TODO: Call db_group.remove_member(db, group_id, user_id, current_user.id)
#     pass


# @router.delete("/{group_id}/leave", status_code=204)
# def leave_group(group_id: int, db: Session = Depends(get_db)):
#     # TODO: Add current_user dependency from auth
#     # TODO: Call db_group.leave_group(db, group_id, current_user.id)
#     pass
