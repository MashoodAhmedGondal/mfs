# routers/groups.py
# Group endpoints - write your logic in the TODO sections

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from models.group import Group, GroupMember
from models.user import User
from schemas.group import GroupCreate, GroupUpdate, GroupResponse, GroupMemberResponse
from auth import get_current_user

router = APIRouter(prefix="/groups", tags=["Groups"])


# ─────────────────────────────────────────────
# CREATE - Create a group
# ─────────────────────────────────────────────

@router.post("/", response_model=GroupResponse, status_code=201)
def create_group(group_data: GroupCreate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    # TODO: Check group name is not already taken
    # TODO: Create group with current_user.id as admin
    # TODO: Add creator as first member
    # TODO: Return the group
    pass


# ─────────────────────────────────────────────
# CREATE - Join a group
# ─────────────────────────────────────────────

@router.post("/{group_id}/join", status_code=201)
def join_group(group_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    # TODO: Check group exists
    # TODO: Check user is not already a member
    # TODO: Add user as member
    # TODO: Return success message
    pass


# ─────────────────────────────────────────────
# READ - Get all groups
# ─────────────────────────────────────────────

@router.get("/", response_model=List[GroupResponse])
def get_all_groups(db: Session = Depends(get_db)):
    # TODO: Get all groups
    # TODO: Return list
    pass


# ─────────────────────────────────────────────
# READ - Get group members
# ─────────────────────────────────────────────

@router.get("/{group_id}/members", response_model=List[GroupMemberResponse])
def get_group_members(group_id: int, db: Session = Depends(get_db)):
    # TODO: Check group exists
    # TODO: Get all members of this group
    # TODO: Return list
    pass


# ─────────────────────────────────────────────
# UPDATE - Update group (admin only)
# ─────────────────────────────────────────────

@router.put("/{group_id}", response_model=GroupResponse)
def update_group(group_id: int, update_data: GroupUpdate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    # TODO: Find group by ID
    # TODO: Check current_user.id == group.admin_id (403 if not)
    # TODO: Update name if provided
    # TODO: Update description if provided
    # TODO: Save and return
    pass


# ─────────────────────────────────────────────
# DELETE - Remove a member (admin only)
# ─────────────────────────────────────────────

@router.delete("/{group_id}/members/{user_id}", status_code=204)
def remove_member(group_id: int, user_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    # TODO: Find group by ID
    # TODO: Check current_user.id == group.admin_id (403 if not)
    # TODO: Find the membership
    # TODO: Delete the membership
    pass


# ─────────────────────────────────────────────
# DELETE - Leave a group
# ─────────────────────────────────────────────

@router.delete("/{group_id}/leave", status_code=204)
def leave_group(group_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    # TODO: Find membership where group_id and user_id == current_user.id
    # TODO: Return 404 if not a member
    # TODO: Delete the membership
    pass
