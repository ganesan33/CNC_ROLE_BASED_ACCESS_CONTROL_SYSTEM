from fastapi import HTTPException, status
from app.services.roles import (
    create_role as create_role_service,
    get_role_by_id,
    get_all_roles,
    update_role as update_role_service,
    delete_role as delete_role_service,
    assign_permissions_to_role as assign_perms_service,
    get_role_permissions
)
from app.schemas import RoleCreate, RoleUpdate, RoleResponse, RolePermissionAssign


def create_role(request: RoleCreate) -> RoleResponse:
    role = create_role_service(request.name, request.description)
    
    if role is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Role name already exists"
        )
    
    return RoleResponse(**role)


def get_role(role_id: int) -> RoleResponse:
    role = get_role_by_id(role_id)
    
    if role is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Role not found"
        )
    
    return RoleResponse(**role)


def list_roles() -> list[RoleResponse]:
    roles = get_all_roles()
    return [RoleResponse(**r) for r in roles]


def update_role(role_id: int, request: RoleUpdate) -> RoleResponse:
    role = update_role_service(role_id, request.name, request.description)
    
    if role is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Role not found"
        )
    
    return RoleResponse(**role)


def delete_role(role_id: int) -> dict:
    success = delete_role_service(role_id)
    
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Role not found"
        )
    
    return {"message": "Role deleted successfully"}


def assign_role_permissions(role_id: int, request: RolePermissionAssign) -> dict:
    role = get_role_by_id(role_id)
    
    if role is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Role not found"
        )
    
    assign_perms_service(role_id, request.permission_ids)
    permissions = get_role_permissions(role_id)
    
    return {"role_id": role_id, "permissions": permissions}
