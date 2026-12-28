
from getpass import getpass


def handle_command(command, conversation):
    session = conversation.session
    command = command.strip().lower()

    if not command.startswith("/"):
        return False

    try:
        if command == "/login":
            conversation.reset_context()
            session.logout()

            name = input("Administrator name: ")
            password = getpass("Password: ")

            if session.login_admin(name, password):
                print("Administrator authenticated.")
            else:
                print("Authentication failed.")

        elif command == "/logout":
            session.logout()
            conversation.reset_context()
            print("Session ended.")

        elif command == "/users":
            users = session.list_profiles()

            for user in users:
                print(
                    f"{user['id']} | "
                    f"{user['name']} | "
                    f"{user['role']}"
                )

        elif command == "/delete":
            session.require_admin()

            name = input("User to delete: ").strip()

            confirmation = input(
                f"Delete {name}? [y/N]: "
            ).strip().lower()

            if confirmation != "y":
                print("Deletion cancelled.")

            elif session.delete_profile(name):
                print("User deleted.")

            else:
                print(
                    "User not found or protected."
                )

        else:
            print("Unknown command.")

    except PermissionError as error:
        print(error)

    return True
