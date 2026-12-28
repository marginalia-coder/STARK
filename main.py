
from core.conversation import Conversation
from core.database import initialize_database
from config import ASSISTANT_NAME
from core.commands import handle_command
import readline


def main():
    initialize_database()
    conversation = Conversation()

    while True:
        user_input = input("Du: ").strip()

        if user_input.lower() == "exit":
            print(f"{ASSISTANT_NAME}: Bis bald!")
            break

        if not user_input:
            continue
        if handle_command(user_input, conversation):
            continue

        response = conversation.respond(user_input)

        print(f"{ASSISTANT_NAME}: {response}")


if __name__ == "__main__":
    main()
