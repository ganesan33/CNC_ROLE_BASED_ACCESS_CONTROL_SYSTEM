import mysql.connector
from mysql.connector import pooling
import os
from dotenv import load_dotenv

load_dotenv()

db_config = {
    "host": os.getenv("DB_HOST", "localhost"),
    "port": int(os.getenv("DB_PORT", 3306)),
    "user": os.getenv("DB_USER", "root"),
    "password": os.getenv("DB_PASSWORD", ""),
    "database": os.getenv("DB_NAME", "rbac_system"),
}

connection_pool = pooling.MySQLConnectionPool(
    pool_name="rbac_pool",
    pool_size=5,
    pool_reset_session=True,
    **db_config
)


def get_db_connection():
    return connection_pool.get_connection()


def execute_query(query: str, params: tuple = None, fetch_one: bool = False):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    try:
        cursor.execute(query, params or ())
        if query.strip().upper().startswith("SELECT"):
            return cursor.fetchone() if fetch_one else cursor.fetchall()
        conn.commit()
        return cursor.lastrowid
    finally:
        cursor.close()
        conn.close()


def execute_many(query: str, params_list: list):
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.executemany(query, params_list)
        conn.commit()
        return cursor.rowcount
    finally:
        cursor.close()
        conn.close()
