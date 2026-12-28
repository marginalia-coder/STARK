from core.ai import AIClient
from core.personality import SYSTEM_PROMPT


class Conversation:

    def __init__(self):
        self.ai = AIClient()

        self.messages = [
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            }
        ]

    def respond(self, user_input):
        user_message = {
            "role": "user",
            "content": user_input
        }

        reply = self.ai.generate_response(
            self.messages + [user_message]
        )

        self.messages.append(user_message)

        self.messages.append({
            "role": "assistant",
            "content": reply
        })

        return reply
    