from app.db.connection import execute_query
from app.utils.password import hash_password
from mysql.connector import IntegrityError


def create_user(username: str, email: str, password: str) -> dict | None:
    password_hash = hash_password(password)
    
    try:
        user_id = execute_query(
            "INSERT INTO users (username, email, password_hash) VALUES (%s, %s, %s)",
            (username, email, password_hash)
        )
        return get_user_by_id(user_id)
    except IntegrityError:
        return None


def get_user_by_id(user_id: int) -> dict | None:
    return execute_query(
        "SELECT id, username, email, is_active, created_at FROM users WHERE id = %s",
        (user_id,),
        fetch_one=True
    )


def get_all_users() -> list:
    return execute_query("SELECT id, username, email, is_active, created_at FROM users")


def update_user_status(user_id: int, is_active: bool) -> dict | None:
    execute_query(
        "UPDATE users SET is_active = %s WHERE id = %s",
        (is_active, user_id)
    )
    return get_user_by_id(user_id)


def assign_roles_to_user(user_id: int, role_ids: list) -> bool:
    # Remove existing roles
    execute_query("DELETE FROM user_roles WHERE user_id = %s", (user_id,))
    
    # Assign new roles
    for role_id in role_ids:
        execute_query(
            "INSERT INTO user_roles (user_id, role_id) VALUES (%s, %s)",
            (user_id, role_id)
        )
    
    return True


def get_user_roles(user_id: int) -> list:
    return execute_query(
        """
        SELECT r.id, r.name, r.description 
        FROM roles r
        JOIN user_roles ur ON r.id = ur.role_id
        WHERE ur.user_id = %s
        """,
        (user_id,)
    )
