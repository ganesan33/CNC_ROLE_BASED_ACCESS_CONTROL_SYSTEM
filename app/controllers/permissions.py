from fastapi import HTTPException, status
from app.services.permissions import (
    create_permission as create_perm_service,
    get_permission_by_id,
    get_all_permissions,
    get_user_permissions
)
from app.schemas import PermissionCreate, PermissionResponse


def create_permission(request: PermissionCreate) -> PermissionResponse:
    permission = create_perm_service(request.name, request.description)
    
    if permission is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Permission name already exists"
        )
    
    return PermissionResponse(**permission)


def get_permission(perm_id: int) -> PermissionResponse:
    permission = get_permission_by_id(perm_id)
    
    if permission is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Permission not found"
        )
    
    return PermissionResponse(**permission)


def list_permissions() -> list[PermissionResponse]:
    permissions = get_all_permissions()
    return [PermissionResponse(**p) for p in permissions]


def list_user_permissions(user_id: int) -> list[PermissionResponse]:
    permissions = get_user_permissions(user_id)
    return [PermissionResponse(**p) for p in permissions]
