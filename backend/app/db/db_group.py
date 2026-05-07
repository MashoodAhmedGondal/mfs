# # db/db_group.py
# # All database functions for Group and GroupMember
# # These are called by routers/groups.py

# from sqlalchemy.orm import Session
# from backend.app.models.group import Group, GroupMember
# from backend.app.schemas.group import GroupCreate, GroupUpdate


# # ─────────────────────────────────────────────
# # CREATE
# # ─────────────────────────────────────────────

# def create_group(db: Session, request: GroupCreate, admin_id: int):
#     # TODO: Check group name is not already taken → raise 400 if it is
#     # TODO: Create new Group with admin_id
#     # TODO: db.add → db.commit → db.refresh
#     # TODO: Add admin as first member in GroupMember table
#     # TODO: return new group
#     pass


# def join_group(db: Session, group_id: int, user_id: int):
#     # TODO: Check group exists → raise 404 if not
#     # TODO: Check user is not already a member → raise 400 if they are
#     # TODO: Create new GroupMember record
#     # TODO: db.add → db.commit
#     # TODO: return success message
#     pass


# # ─────────────────────────────────────────────
# # READ
# # ─────────────────────────────────────────────

# def get_all_groups(db: Session):
#     # TODO: db.query(Group).all()
#     # TODO: return list of groups
#     pass


# def get_group_members(db: Session, group_id: int):
#     # TODO: Check group exists → raise 404 if not
#     # TODO: db.query(GroupMember).filter(GroupMember.group_id == group_id).all()
#     # TODO: return list of members
#     pass


# # ─────────────────────────────────────────────
# # UPDATE
# # ─────────────────────────────────────────────

# def update_group(db: Session, group_id: int, request: GroupUpdate, current_user_id: int):
#     # TODO: Find group by ID → raise 404 if not found
#     # TODO: Check current_user_id == group.admin_id → raise 403 if not
#     # TODO: Update name if provided
#     # TODO: Update description if provided
#     # TODO: db.commit → db.refresh
#     # TODO: return updated group
#     pass


# # ─────────────────────────────────────────────
# # DELETE
# # ─────────────────────────────────────────────

# def remove_member(db: Session, group_id: int, user_id: int, current_user_id: int):
#     # TODO: Find group by ID → raise 404 if not found
#     # TODO: Check current_user_id == group.admin_id → raise 403 if not
#     # TODO: Find GroupMember record → raise 404 if not found
#     # TODO: db.delete → db.commit
#     pass


# def leave_group(db: Session, group_id: int, user_id: int):
#     # TODO: Find GroupMember where group_id and user_id match
#     # TODO: Raise 404 if not a member
#     # TODO: db.delete → db.commit
#     pass
