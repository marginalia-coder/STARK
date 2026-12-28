
from core.ai import AIClient
from core.personality import SYSTEM_PROMPT
from core.session import Session
from core.identity import IdentityDetector


class Conversation:

    def __init__(self):
        self.ai_client = AIClient()
        self.session = Session()
        self.identity_detector = IdentityDetector(
            self.ai_client
        )

        self.reset_context()

    def reset_context(self):
        self.messages = [
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            }
        ]

    def switch_user(self, name):
        current_name = self.session.user_name

        if (
            current_name is not None
            and current_name.casefold() == name.casefold()
        ):
            return False

        self.session.identify(name)
        self.reset_context()

        return True

    def respond(self, user_message):
        detected_name = self.identity_detector.detect(
            user_message
        )

        if detected_name:
            self.switch_user(detected_name)

        messages = self.messages + [
            {
                "role": "user",
                "content": user_message
            }
        ]

        response = self.ai_client.generate_response(messages)

        self.messages.append({
            "role": "user",
            "content": user_message
        })

        self.messages.append({
            "role": "assistant",
            "content": response
        })

        return response
