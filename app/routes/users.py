from fastapi import APIRouter, Depends
from app.controllers.users import (
    create_user,
    get_user,
    list_users,
    update_user_status,
    assign_user_roles
)
from app.middlewares.auth import require_permission
from app.schemas import UserCreate, UserResponse, UserStatusUpdate, UserRoleAssign

router = APIRouter(prefix="/users", tags=["Users"])


@router.post("/", response_model=UserResponse, dependencies=[Depends(require_permission("CREATE_USER"))])
def create_user_route(request: UserCreate):
    return create_user(request)


@router.get("/", response_model=list[UserResponse], dependencies=[Depends(require_permission("READ_USER"))])
def list_users_route():
    return list_users()


@router.get("/{user_id}", response_model=UserResponse, dependencies=[Depends(require_permission("READ_USER"))])
def get_user_route(user_id: int):
    return get_user(user_id)


@router.patch("/{user_id}/status", response_model=UserResponse)
def update_user_status_route(user_id: int, request: UserStatusUpdate):
    return update_user_status(user_id, request)


@router.post("/{user_id}/roles", dependencies=[Depends(require_permission("ASSIGN_ROLE"))])
def assign_user_roles_route(user_id: int, request: UserRoleAssign):
    return assign_user_roles(user_id, request)
