from app.db.connection import execute_query
from mysql.connector import IntegrityError


def create_role(name: str, description: str = None) -> dict | None:
    try:
        role_id = execute_query(
            "INSERT INTO roles (name, description) VALUES (%s, %s)",
            (name, description)
        )
        return get_role_by_id(role_id)
    except IntegrityError:
        return None


def get_role_by_id(role_id: int) -> dict | None:
    return execute_query(
        "SELECT id, name, description, created_at FROM roles WHERE id = %s",
        (role_id,),
        fetch_one=True
    )


def get_all_roles() -> list:
    return execute_query("SELECT id, name, description, created_at FROM roles")


def update_role(role_id: int, name: str = None, description: str = None) -> dict | None:
    role = get_role_by_id(role_id)
    if role is None:
        return None
    
    new_name = name if name else role["name"]
    new_description = description if description else role["description"]
    
    execute_query(
        "UPDATE roles SET name = %s, description = %s WHERE id = %s",
        (new_name, new_description, role_id)
    )
    
    return get_role_by_id(role_id)


def delete_role(role_id: int) -> bool:
    role = get_role_by_id(role_id)
    if role is None:
        return False
    
    execute_query("DELETE FROM roles WHERE id = %s", (role_id,))
    return True


def assign_permissions_to_role(role_id: int, permission_ids: list) -> bool:
    # Remove existing permissions
    execute_query("DELETE FROM role_permissions WHERE role_id = %s", (role_id,))
    
    # Assign new permissions
    for perm_id in permission_ids:
        execute_query(
            "INSERT INTO role_permissions (role_id, permission_id) VALUES (%s, %s)",
            (role_id, perm_id)
        )
    
    return True


def get_role_permissions(role_id: int) -> list:
    return execute_query(
        """
        SELECT p.id, p.name, p.description 
        FROM permissions p
        JOIN role_permissions rp ON p.id = rp.permission_id
        WHERE rp.role_id = %s
        """,
        (role_id,)
    )
