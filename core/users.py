from core.database import get_connection


def get_user(name):
    name = name.strip()

    with get_connection() as connection:
        user = connection.execute(
            "SELECT * FROM users WHERE name = ?",
            (name,)
        ).fetchone()

        return dict(user) if user else None


def create_user(name):
    name = name.strip()

    if not name:
        raise ValueError("User name cannot be empty.")

    with get_connection() as connection:
        cursor = connection.execute(
            "INSERT INTO users (name, role) VALUES (?, ?)",
            (name, "learner")
        )

        user_id = cursor.lastrowid

        user = connection.execute(
            "SELECT * FROM users WHERE id = ?",
            (user_id,)
        ).fetchone()

        return dict(user)


def list_users():
    with get_connection() as connection:
        users = connection.execute(
            "SELECT * FROM users ORDER BY id"
        ).fetchall()

        return [dict(user) for user in users]


def update_last_seen(user_id):
    with get_connection() as connection:
        connection.execute("""
            UPDATE users
            SET last_seen = CURRENT_TIMESTAMP
            WHERE id = ?
        """, (user_id,))
        