
import sqlite3
from contextlib import contextmanager

from config import DATA_DIR, DATABASE_PATH


@contextmanager
def get_connection():
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row

    connection.execute("PRAGMA foreign_keys = ON")

    try:
        yield connection
        connection.commit()

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


def initialize_database():
    with get_connection() as connection:

        # Create the users table
        connection.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL COLLATE NOCASE UNIQUE,
                role TEXT NOT NULL DEFAULT 'learner'
                    CHECK (role IN ('admin', 'learner')),
                created_at TEXT NOT NULL
                    DEFAULT CURRENT_TIMESTAMP,
                last_seen TEXT NOT NULL
                    DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # Allow only one administrator
        connection.execute("""
            CREATE UNIQUE INDEX IF NOT EXISTS sole_admin
            ON users(role)
            WHERE role = 'admin'
        """)

        # Store administrator authentication credentials
        connection.execute("""
            CREATE TABLE IF NOT EXISTS admin_credentials (
                user_id INTEGER PRIMARY KEY,
                password_hash TEXT NOT NULL,
                salt TEXT NOT NULL,
                FOREIGN KEY (user_id)
                    REFERENCES users(id)
                    ON DELETE CASCADE
            )
        """)
