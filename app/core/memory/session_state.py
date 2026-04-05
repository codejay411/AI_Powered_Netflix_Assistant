from typing import Dict, Any
import uuid

from app.utils.logger import get_logger

logger = get_logger(__name__)


# -----------------------------------
# 🔹 Session State Manager
# -----------------------------------
class SessionState:
    """
    Manages session-specific state
    """

    def __init__(self):
        # session_id -> state
        self.sessions: Dict[str, Dict[str, Any]] = {}

    # -----------------------------------
    # 🔹 Create New Session
    # -----------------------------------
    def create_session(self) -> str:
        session_id = str(uuid.uuid4())

        self.sessions[session_id] = {
            "state": {},
            "steps": {}
        }

        logger.info("session_created", session_id=session_id)

        return session_id

    # -----------------------------------
    # 🔹 Get Session
    # -----------------------------------
    def get_session(self, session_id: str) -> Dict[str, Any]:
        if session_id not in self.sessions:
            logger.warning("session_not_found", session_id=session_id)
            return self.create_session()

        return self.sessions[session_id]

    # -----------------------------------
    # 🔹 Set Value in Session
    # -----------------------------------
    def set(self, session_id: str, key: str, value: Any):
        session = self.get_session(session_id)

        session["state"][key] = value

        logger.info(
            "session_state_set",
            session_id=session_id,
            key=key
        )

    # -----------------------------------
    # 🔹 Get Value from Session
    # -----------------------------------
    def get(self, session_id: str, key: str, default=None) -> Any:
        session = self.get_session(session_id)

        return session["state"].get(key, default)

    # -----------------------------------
    # 🔹 Store Step Result
    # -----------------------------------
    def store_step_result(self, session_id: str, step: int, result: Any):
        session = self.get_session(session_id)

        session["steps"][step] = result

        logger.info(
            "session_step_stored",
            session_id=session_id,
            step=step
        )

    # -----------------------------------
    # 🔹 Get Step Result
    # -----------------------------------
    def get_step_result(self, session_id: str, step: int):
        session = self.get_session(session_id)

        return session["steps"].get(step)

    # -----------------------------------
    # 🔹 Get Full Session State
    # -----------------------------------
    def get_full_state(self, session_id: str) -> Dict[str, Any]:
        session = self.get_session(session_id)

        return session

    # -----------------------------------
    # 🔹 Reset Session
    # -----------------------------------
    def reset_session(self, session_id: str):
        self.sessions[session_id] = {
            "state": {},
            "steps": {}
        }

        logger.info("session_reset", session_id=session_id)

    # -----------------------------------
    # 🔹 Delete Session
    # -----------------------------------
    def delete_session(self, session_id: str):
        if session_id in self.sessions:
            del self.sessions[session_id]

            logger.info("session_deleted", session_id=session_id)


# -----------------------------------
# 🔹 Singleton Instance
# -----------------------------------
session_state = SessionState()