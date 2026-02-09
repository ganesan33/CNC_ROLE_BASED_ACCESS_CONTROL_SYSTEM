from fastapi import APIRouter, Depends
from app.controllers.roles import (
    create_role,
    get_role,
    list_roles,
    update_role,
    delete_role,
    assign_role_permissions
)
from app.middlewares.auth import require_permission
from app.schemas import RoleCreate, RoleUpdate, RoleResponse, RolePermissionAssign

router = APIRouter(prefix="/roles", tags=["Roles"])


@router.post("/", response_model=RoleResponse, dependencies=[Depends(require_permission("CREATE_ROLE"))])
def create_role_route(request: RoleCreate):
    return create_role(request)


@router.get("/", response_model=list[RoleResponse], dependencies=[Depends(require_permission("READ_ROLE"))])
def list_roles_route():
    return list_roles()


@router.get("/{role_id}", response_model=RoleResponse, dependencies=[Depends(require_permission("READ_ROLE"))])
def get_role_route(role_id: int):
    return get_role(role_id)


@router.put("/{role_id}", response_model=RoleResponse, dependencies=[Depends(require_permission("UPDATE_ROLE"))])
def update_role_route(role_id: int, request: RoleUpdate):
    return update_role(role_id, request)


@router.delete("/{role_id}", dependencies=[Depends(require_permission("DELETE_ROLE"))])
def delete_role_route(role_id: int):
    return delete_role(role_id)


@router.post("/{role_id}/permissions", dependencies=[Depends(require_permission("ASSIGN_PERMISSION"))])
def assign_role_permissions_route(role_id: int, request: RolePermissionAssign):
    return assign_role_permissions(role_id, request)
