
from getpass import getpass

from core.database import initialize_database
from core.auth import admin_exists, register_admin


def main():
    initialize_database()

    if admin_exists():
        print("Administrator already registered.")
        return

    print("STARK — Administrator Setup")

    name = input("Administrator name: ").strip()
    password = getpass("Choose password: ")
    confirmation = getpass("Confirm password: ")

    if password != confirmation:
        print("Passwords do not match.")
        return

    try:
        register_admin(name, password)
        print("Administrator registered successfully.")

    except (ValueError, PermissionError) as error:
        print(error)


if __name__ == "__main__":
    main()
