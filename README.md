# S.T.A.R.K.

**Speech Tutor with Attitude, Repartée and Knowledge**

STARK is an experimental AI companion project focused on natural, personalized German-language conversations.

Its conversational assistant, Tony, is being designed to be intelligent, witty, and somewhat sarcastic while helping users improve their German through everyday conversations.

## Current development status

STARK is currently being developed and tested on macOS.

Implemented features:

- Text-based German conversations.
- Cloud AI integration through Groq.
- Configurable AI model selection.
- Initial personality and language correction instructions.
- Conversation context and short-term session memory.
- Natural speaker introduction detection.
- Automatic user profile creation and retrieval.
- Persistent user profiles using SQLite.
- Conversational user switching and context isolation.
- Password-protected administrator authentication.
- Role-based access control for administrative operations.
- Administrator-controlled user management and profile deletion.
- Modular Python architecture.

## Next milestone

Persistent and adaptive learning memory. This is to allow Tony to retain individual learning progress, vocabulary, recurring grammatical mistakes, personal interests, and learning preferences across conversations.

## Technology stack

- Python
- Groq API
- GPT-OSS 120B
- SQLite
- python-dotenv

## Privacy and security

API credentials and local user databases are excluded from version control.

Authentication and administrative operations are processed locally.

Conversational processing uses an external AI provider. Raw conversation history is maintained in memory during active sessions and is not persistently stored by STARK.

Name-based learner identification does not currently constitute secure authentication.

## Project status

Under active development.