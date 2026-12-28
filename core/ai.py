from groq import Groq
from config import AI_PROVIDER, AI_MODEL


class AIClient:

    def __init__(self):
        if AI_PROVIDER == "groq":
            self.client = Groq()
        else:
            raise ValueError(
                f"Unsupported AI provider: {AI_PROVIDER}"
            )

    def generate_response(self, messages):
        response = self.client.chat.completions.create(
            model=AI_MODEL,
            messages=messages
        )

        return response.choices[0].message.content
    