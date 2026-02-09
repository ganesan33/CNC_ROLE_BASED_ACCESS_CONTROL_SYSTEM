from app.db.connection import execute_query
from mysql.connector import IntegrityError


def create_permission(name: str, description: str = None) -> dict | None:
    try:
        perm_id = execute_query(
            "INSERT INTO permissions (name, description) VALUES (%s, %s)",
            (name, description)
        )
        return get_permission_by_id(perm_id)
    except IntegrityError:
        return None


def get_permission_by_id(perm_id: int) -> dict | None:
    return execute_query(
        "SELECT id, name, description, created_at FROM permissions WHERE id = %s",
        (perm_id,),
        fetch_one=True
    )


def get_all_permissions() -> list:
    return execute_query("SELECT id, name, description, created_at FROM permissions")


def get_user_permissions(user_id: int) -> list:
    return execute_query(
        """
        SELECT p.id, p.name, p.description
        FROM permissions p
        INNER JOIN role_permissions rp ON p.id = rp.permission_id
        INNER JOIN user_roles ur ON rp.role_id = ur.role_id
        INNER JOIN users u ON ur.user_id = u.id
        WHERE u.id = %s AND u.is_active = 1
        """,
        (user_id,)
    )
