
import hashlib
import hmac
import secrets

from core.database import get_connection


ITERATIONS = 600_000


def hash_password(password, salt):
    return hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        ITERATIONS
    ).hex()


def admin_exists():
    with get_connection() as connection:
        admin = connection.execute(
            "SELECT id FROM users WHERE role = 'admin'"
        ).fetchone()

        return admin is not None


def register_admin(name, password):
    name = name.strip()

    if not name:
        raise ValueError("Name cannot be empty.")

    if len(password) < 12:
        raise ValueError(
            "Password must contain at least 12 characters."
        )

    salt = secrets.token_bytes(32)
    password_hash = hash_password(password, salt)

    with get_connection() as connection:
        connection.execute("BEGIN IMMEDIATE")

        existing = connection.execute(
            "SELECT id FROM users WHERE role = 'admin'"
        ).fetchone()

        if existing:
            raise PermissionError(
                "An administrator already exists."
            )

        cursor = connection.execute(
            "INSERT INTO users (name, role) VALUES (?, ?)",
            (name, "admin")
        )

        connection.execute("""
            INSERT INTO admin_credentials
            (user_id, password_hash, salt)
            VALUES (?, ?, ?)
        """, (
            cursor.lastrowid,
            password_hash,
            salt.hex()
        ))


def authenticate_admin(name, password):
    with get_connection() as connection:
        credentials = connection.execute("""
            SELECT c.password_hash, c.salt
            FROM admin_credentials c
            JOIN users u ON u.id = c.user_id
            WHERE u.name = ? AND u.role = 'admin'
        """, (name.strip(),)).fetchone()

    if credentials is None:
        return False

    supplied_hash = hash_password(
        password,
        bytes.fromhex(credentials["salt"])
    )

    return hmac.compare_digest(
        supplied_hash,
        credentials["password_hash"]
    )
