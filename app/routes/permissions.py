from fastapi import APIRouter, Depends
from app.controllers.permissions import (
    create_permission,
    get_permission,
    list_permissions,
    list_user_permissions
)
from app.middlewares.auth import require_permission, get_current_user
from app.schemas import PermissionCreate, PermissionResponse

router = APIRouter(prefix="/permissions", tags=["Permissions"])


@router.post("/", response_model=PermissionResponse, dependencies=[Depends(require_permission("CREATE_PERMISSION"))])
def create_permission_route(request: PermissionCreate):
    return create_permission(request)


@router.get("/", response_model=list[PermissionResponse], dependencies=[Depends(require_permission("READ_PERMISSION"))])
def list_permissions_route():
    return list_permissions()


@router.get("/{perm_id}", response_model=PermissionResponse, dependencies=[Depends(require_permission("READ_PERMISSION"))])
def get_permission_route(perm_id: int):
    return get_permission(perm_id)


@router.get("/user/{user_id}", response_model=list[PermissionResponse], dependencies=[Depends(get_current_user)])
def list_user_permissions_route(user_id: int):
    return list_user_permissions(user_id)
