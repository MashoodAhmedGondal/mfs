# routers/groups.py
# Group endpoints - fill in the logic in the TODO sections

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from backend.app.database import get_db
from backend.app.models.group import Group, GroupMember
from backend.app.schemas.group import GroupCreate, GroupUpdate, GroupResponse, GroupMemberResponse

router = APIRouter(prefix="/groups", tags=["Groups"])


# ─────────────────────────────────────────────
# CREATE - Create a new group
# ─────────────────────────────────────────────

@router.post("/", status_code=201)
def create_group(group_data: GroupCreate, db: Session = Depends(get_db)):
    # TODO: Add current_user dependency from auth
    # TODO: Check group name is not already taken → raise 400 if it is
    # TODO: Create group with current_user.id as admin_id
    # TODO: Add creator as first member in GroupMember table
    # TODO: Return the new group
    pass


# ─────────────────────────────────────────────
# CREATE - Join a group
# ─────────────────────────────────────────────

@router.post("/{group_id}/join", status_code=201)
def join_group(group_id: int, db: Session = Depends(get_db)):
    # TODO: Add current_user dependency from auth
    # TODO: Check group exists → raise 404 if not
    # TODO: Check user is not already a member → raise 400 if they are
    # TODO: Add user as member in GroupMember table
    # TODO: Return success message
    pass


# ─────────────────────────────────────────────
# READ - Get all groups
# ─────────────────────────────────────────────

@router.get("/")
def get_all_groups(db: Session = Depends(get_db)):
    # TODO: Get all groups from database
    # TODO: Return list of groups
    pass


# ─────────────────────────────────────────────
# READ - Get members of a group
# ─────────────────────────────────────────────

@router.get("/{group_id}/members")
def get_group_members(group_id: int, db: Session = Depends(get_db)):
    # TODO: Check group exists → raise 404 if not
    # TODO: Get all GroupMember records for this group
    # TODO: Return list of members
    pass


# ─────────────────────────────────────────────
# UPDATE - Update group info (admin only)
# ─────────────────────────────────────────────

@router.put("/{group_id}")
def update_group(group_id: int, update_data: GroupUpdate, db: Session = Depends(get_db)):
    # TODO: Add current_user dependency from auth
    # TODO: Find group by ID → raise 404 if not found
    # TODO: Check current_user.id == group.admin_id → raise 403 if not
    # TODO: Update name if provided
    # TODO: Update description if provided
    # TODO: Save and return updated group
    pass


# ─────────────────────────────────────────────
# DELETE - Remove a member from group (admin only)
# ─────────────────────────────────────────────

@router.delete("/{group_id}/members/{user_id}", status_code=204)
def remove_member(group_id: int, user_id: int, db: Session = Depends(get_db)):
    # TODO: Add current_user dependency from auth
    # TODO: Find group by ID → raise 404 if not found
    # TODO: Check current_user.id == group.admin_id → raise 403 if not
    # TODO: Find the GroupMember record → raise 404 if not found
    # TODO: Delete the membership
    pass


# ─────────────────────────────────────────────
# DELETE - Leave a group
# ─────────────────────────────────────────────

@router.delete("/{group_id}/leave", status_code=204)
def leave_group(group_id: int, db: Session = Depends(get_db)):
    # TODO: Add current_user dependency from auth
    # TODO: Find GroupMember where group_id and user_id == current_user.id
    # TODO: Raise 404 if not a member
    # TODO: Delete the membership
    pass
