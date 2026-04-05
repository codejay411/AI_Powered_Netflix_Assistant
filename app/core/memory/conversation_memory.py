from typing import List, Dict
import uuid

from app.utils.logger import get_logger

logger = get_logger(__name__)


# -----------------------------------
# 🔹 Conversation Memory
# -----------------------------------
class ConversationMemory:
    """
    Stores chat history per session
    """

    def __init__(self, max_history: int = 10):
        # session_id -> messages
        self.conversations: Dict[str, List[Dict[str, str]]] = {}
        self.max_history = max_history

    # -----------------------------------
    # 🔹 Create Session
    # -----------------------------------
    def create_session(self) -> str:
        session_id = str(uuid.uuid4())

        self.conversations[session_id] = []

        logger.info("conversation_session_created", session_id=session_id)

        return session_id

    # -----------------------------------
    # 🔹 Add Message
    # -----------------------------------
    def add_message(self, session_id: str, role: str, content: str):
        """
        role: 'user' or 'assistant'
        """

        if session_id not in self.conversations:
            self.conversations[session_id] = []

        self.conversations[session_id].append({
            "role": role,
            "content": content
        })

        # Trim history
        if len(self.conversations[session_id]) > self.max_history:
            self.conversations[session_id] = self.conversations[session_id][-self.max_history:]

        logger.info(
            "message_added",
            session_id=session_id,
            role=role
        )

    # -----------------------------------
    # 🔹 Get Conversation History
    # -----------------------------------
    def get_history(self, session_id: str) -> List[Dict[str, str]]:
        return self.conversations.get(session_id, [])

    # -----------------------------------
    # 🔹 Clear Conversation
    # -----------------------------------
    def clear_history(self, session_id: str):
        self.conversations[session_id] = []

        logger.info("conversation_cleared", session_id=session_id)

    # -----------------------------------
    # 🔹 Format History for LLM
    # -----------------------------------
    def format_for_llm(self, session_id: str) -> str:
        """
        Convert conversation into text format for prompts
        """

        history = self.get_history(session_id)

        formatted = ""

        for msg in history:
            role = msg["role"]
            content = msg["content"]

            if role == "user":
                formatted += f"User: {content}\n"
            else:
                formatted += f"Assistant: {content}\n"

        return formatted.strip()


# -----------------------------------
# 🔹 Singleton Instance
# -----------------------------------
conversation_memory = ConversationMemory()