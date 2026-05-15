# routers/groups.py
# Takes input from user → calls db function → returns response

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from backend.app.database import get_db
from backend.app.schemas.group import GroupCreate, GroupUpdate,JoinGroupMember
from backend.app.db import db_group
from backend.app.auth import create_access_token, get_current_user
from typing import List, Annotated
from backend.app.models.user import DBUser
from backend.app.schemas.group import GroupResponse

router = APIRouter(prefix="/groups", tags=["Groups"])

DB = Annotated[Session, Depends(get_db)]
CurrentUser = Annotated[DBUser, Depends(get_current_user)]

@router.post("/create", status_code=201,response_model=GroupResponse)
def create_group(group_data: GroupCreate, db : DB, current_user : CurrentUser):
    return db_group.create_group(db, group_data, current_user.id)

@router.post("/{group_id}/post", status_code=200)
def get_group_post(group_id: int,db : DB,current_user : CurrentUser):
    return db_group.get_group_post(db, group_id, current_user.id)

@router.post("/{group_id}/join", status_code=201, response_model= JoinGroupMember) #using schema to display 2 Attributes and using @property
def join_group(group_id: int, db: DB ,current_user : CurrentUser):
    return db_group.join_group(db, group_id, current_user.id)

@router.get("/")
def get_all_groups(db: Session = Depends(get_db)):
    return db_group.get_all_groups(db)


@router.get("/{group_id}/members")
def get_group_members(group_id: int, db: DB ,current_user : CurrentUser):
    return db_group.get_group_members(db, group_id)


@router.patch("/{group_id}")
def update_group(group_id: int, update_data: GroupUpdate, db: DB ,current_user : CurrentUser):
    return  db_group.update_group(db, group_id, update_data, current_user.id)


@router.delete("/{group_id}/members/{user_id}", status_code=200)
def remove_member(group_id: int, user_id: int, db: DB ,current_user : CurrentUser):
    return db_group.remove_member(db, group_id, user_id, current_user.id)


@router.delete("/{group_id}/leave", status_code=200)
def leave_group(group_id: int, db: DB ,current_user : CurrentUser):
    return db_group.leave_group(db, group_id,current_user.id)
