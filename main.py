from config import ASSISTANT_NAME
from core.conversation import Conversation


def main():
    conversation = Conversation()

    while True:
        user_input = input("Du: ").strip()

        if user_input.lower() == "exit":
            print(
                f"{ASSISTANT_NAME}: Bis zum nächsten Mal!"
            )
            break

        if not user_input:
            continue

        reply = conversation.respond(user_input)

        print(f"{ASSISTANT_NAME}: {reply}")


if __name__ == "__main__":
    main()
    