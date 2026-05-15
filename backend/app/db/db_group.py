# db/db_group.py
# All database functions for Group and GroupMember
# These are called by routers/groups.py

from sqlalchemy.orm import Session

from backend.app.models import DBPost
from backend.app.models.group import DBGroup, DBGroupMember
from backend.app.schemas.group import GroupCreate, GroupUpdate ,JoinGroupMember
from fastapi import HTTPException,status
from backend.app.models.user import DBUser

# ─────────────────────────────────────────────
# CREATE
# ─────────────────────────────────────────────

def create_group(db: Session, request: GroupCreate, admin_id: int):
    if db.query(DBGroup).filter(DBGroup.name == request.name).first():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Group name already exists"
        )
    new_group = DBGroup(
        name = request.name,
        description = request.description,
        admin_id = admin_id
    )
    db.add(new_group)
    db.commit()
    db.refresh(new_group)

    admin_membership = DBGroupMember(
        group_id=new_group.id,
        user_id=admin_id
    )
    db.add(admin_membership)
    db.commit()

    return new_group


def join_group(db: Session, group_id: int, user_id: int):
    if not db.query(DBGroup).filter(DBGroup.id == group_id).first():
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="A Group with such name does not exists")

    if db.query(DBGroupMember).filter(DBGroupMember.group_id == group_id, DBGroupMember.user_id == user_id
                                      ).first():
        raise HTTPException(status_code=400, detail="You are already a member of this group")

    new_group_member = DBGroupMember(
        group_id=group_id,
        user_id=user_id,
    )

    db.add(new_group_member)
    db.commit()
    db.refresh(new_group_member)
    return new_group_member


# ─────────────────────────────────────────────
# READ
# ─────────────────────────────────────────────

def get_all_groups(db: Session):
    return db.query(DBGroup).all()

def get_group_post(db : Session, group_id : int, user_id : int):
    group_post = db.query(DBPost).filter(DBPost.group_id == group_id).all()
    return group_post

def get_group_members(db: Session, group_id: int):
    group = db.query(DBGroup).filter(DBGroup.id == group_id).first()
    if not group:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Group not found"
        )
    return {
        "group_name": group.name,
        "total_members": len(group.members),
        "members": [member.member.username for member in group.members]
    }

# ─────────────────────────────────────────────
# UPDATE
# ─────────────────────────────────────────────

def update_group(db: Session, group_id: int, request: GroupUpdate, current_user_id: int):
    group = db.query(DBGroup).filter(DBGroup.id == group_id).first()
    if not group:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Group not found"
        )
    if group.admin_id != current_user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="only the group admin can perform this action"
        )
    if request.name is not None:
        group.name = request.name
    if request.description is not None:
        group.description = request.description

        db.commit()
        db.refresh(group)
        return group

# ─────────────────────────────────────────────
# DELETE
# ─────────────────────────────────────────────

def remove_member(db: Session, group_id: int, user_id: int, current_user_id: int):
    group = db.query(DBGroup).filter(DBGroup.id == group_id).first()
    if not group:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Group not found"
        )
    if group.admin_id != current_user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="only the group admin can perform this action"
        )

    member = db.query(DBGroupMember).filter(
        DBGroupMember.group_id == group_id,
        DBGroupMember.user_id == user_id
    ).first()
    if not member:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Member not found in this group"
        )
    db.delete( member)
    db.commit()
    return {"detail": "Member removed successfully"}

def leave_group(db: Session, group_id: int, user_id: int):
    group = db.query(DBGroup).filter(DBGroup.id == group_id).first()
    if not group:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Group not found"
        )
    member = db.query(DBGroupMember).filter(
        DBGroupMember.group_id == group_id,
        DBGroupMember.user_id == user_id
    ).first()
    if not member:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="You are not member of this group"
        )
    if user_id == member.group.admin_id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Admin cannot remove themselves from the group.(For now)"
        )

    db.delete( member)
    db.commit()
    return {"detail": "Left the group successfully"}