from app.db.connection import execute_query
from app.utils.password import verify_password
from app.utils.jwt import create_access_token


def authenticate_user(username: str, password: str) -> dict | None:
    user = execute_query(
        "SELECT id, username, email, password_hash, is_active FROM users WHERE username = %s",
        (username,),
        fetch_one=True
    )
    
    if user is None:
        return None
    
    if not verify_password(password, user["password_hash"]):
        return None
    
    return user


def create_token_for_user(user: dict) -> str:
    return create_access_token({"sub": user["id"], "username": user["username"]})
