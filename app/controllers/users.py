from fastapi import HTTPException, status
from app.services.users import (
    create_user as create_user_service,
    get_user_by_id,
    get_all_users,
    update_user_status as update_status_service,
    assign_roles_to_user as assign_roles_service,
    get_user_roles
)
from app.schemas import UserCreate, UserResponse, UserStatusUpdate, UserRoleAssign


def create_user(request: UserCreate) -> UserResponse:
    user = create_user_service(request.username, request.email, request.password)
    
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username or email already exists"
        )
    
    return UserResponse(**user)


def get_user(user_id: int) -> UserResponse:
    user = get_user_by_id(user_id)
    
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    return UserResponse(**user)


def list_users() -> list[UserResponse]:
    users = get_all_users()
    return [UserResponse(**u) for u in users]


def update_user_status(user_id: int, request: UserStatusUpdate) -> UserResponse:
    user = update_status_service(user_id, request.is_active)
    
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    return UserResponse(**user)


def assign_user_roles(user_id: int, request: UserRoleAssign) -> dict:
    user = get_user_by_id(user_id)
    
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    assign_roles_service(user_id, request.role_ids)
    roles = get_user_roles(user_id)
    
    return {"user_id": user_id, "roles": roles}
