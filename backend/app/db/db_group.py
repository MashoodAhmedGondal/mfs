# db/db_group.py
# All database functions for Group and GroupMember
# These are called by routers/groups.py

from sqlalchemy.orm import Session
from backend.app.models.group import Group, GroupMember
from backend.app.schemas.group import GroupCreate, GroupUpdate ,JoinGroupMember
from fastapi import HTTPException,status
from backend.app.models.user import User

# ─────────────────────────────────────────────
# CREATE
# ─────────────────────────────────────────────

def create_group(db: Session, request: GroupCreate, admin_id: int):
    if db.query(Group).filter(Group.name == request.name).first():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Group name already exists"
        )
    new_group = Group(
        name = request.name,
        description = request.description,
        admin_id = admin_id
    )
    db.add(new_group)
    db.commit()
    db.refresh(new_group)

    admin_membership = GroupMember(
        group_id=new_group.id,
        user_id=admin_id
    )
    db.add(admin_membership)
    db.commit()

    return new_group


def join_group(db: Session, group_id: int, current_user: User, response_model=JoinGroupMember):
    if not db.query(Group).filter(Group.id == group_id).first():
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="A Group with such name does not exists")

    if db.query(GroupMember).filter(GroupMember.group_id == group_id,GroupMember.user_id == current_user.id
    ).first():
        raise HTTPException(status_code=400, detail="You are already a member of this group")

    new_group_member = GroupMember(
        group_id=group_id,
        user_id=current_user.id,
    )

    db.add(new_group_member)
    db.commit()
    db.refresh(new_group_member)
    return new_group_member


# ─────────────────────────────────────────────
# READ
# ─────────────────────────────────────────────

def get_all_groups(db: Session):
    return db.query(Group).all()

def get_group_members(db: Session, group_id: int):
     group_members = db.query(GroupMember).filter(GroupMember.group_id == group_id).all()
     if not group:
         raise HTTPException(
             status_code=status.HTTP_404_NOT_FOUND,
             detail="Group not found"
         )

     return group_members

# ─────────────────────────────────────────────
# UPDATE
# ─────────────────────────────────────────────

def update_group(db: Session, group_id: int, request: GroupUpdate, current_user_id: int):
    # TODO: Find group by ID → raise 404 if not found
    # TODO: Check current_user_id == group.admin_id → raise 403 if not
    # TODO: Update name if provided
    # TODO: Update description if provided
    # TODO: db.commit → db.refresh
    # TODO: return updated group
    pass


# ─────────────────────────────────────────────
# DELETE
# ─────────────────────────────────────────────

def remove_member(db: Session, group_id: int, user_id: int, current_user_id: int):
    # TODO: Find group by ID → raise 404 if not found
    # TODO: Check current_user_id == group.admin_id → raise 403 if not
    # TODO: Find GroupMember record → raise 404 if not found
    # TODO: db.delete → db.commit
    pass


def leave_group(db: Session, group_id: int, user_id: int):
    # TODO: Find GroupMember where group_id and user_id match
    # TODO: Raise 404 if not a member
    # TODO: db.delete → db.commit
    pass
