
from core.users import get_user, create_user, update_last_seen
from core.auth import authenticate_admin


class Session:

    def __init__(self):
        self.user = None
        self._admin_authenticated = False

    def identify(self, name):
        self.logout()

        user = get_user(name)

        if user is None:
            user = create_user(name)

        if user["role"] == "admin":
            return None

        self.user = user
        update_last_seen(user["id"])

        return user

    def login_admin(self, name, password):
        self.logout()

        if not authenticate_admin(name, password):
            return False

        self.user = get_user(name)
        self._admin_authenticated = True

        update_last_seen(self.user["id"])

        return True

    def logout(self):
        self.user = None
        self._admin_authenticated = False

    @property
    def is_admin(self):
        return (
            self.user is not None
            and self.user["role"] == "admin"
            and self._admin_authenticated
        )

    @property
    def user_id(self):
        return self.user["id"] if self.user else None

    @property
    def user_name(self):
        return self.user["name"] if self.user else None

    @property
    def is_identified(self):
        return self.user is not None

    def require_admin(self):
        if not self.is_admin:
            raise PermissionError(
                "Administrator authentication required."
            )

    def list_profiles(self):
        from core.users import list_users

        self.require_admin()
        return list_users()

    def delete_profile(self, name):
        from core.database import get_connection

        self.require_admin()

        with get_connection() as connection:
            cursor = connection.execute("""
                DELETE FROM users
                WHERE name = ? AND role = 'learner'
            """, (name.strip(),))

            return cursor.rowcount > 0
