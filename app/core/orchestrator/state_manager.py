from typing import Any, Dict, Optional

from app.utils.logger import get_logger

logger = get_logger(__name__)


# -----------------------------------
# 🔹 State Manager Class
# -----------------------------------
class StateManager:
    """
    Manages execution state across planner steps
    Stores intermediate outputs and shared context
    """

    def __init__(self):
        self.state: Dict[str, Any] = {}
        self.step_results: Dict[int, Any] = {}

    # -----------------------------------
    # 🔹 Store Step Result
    # -----------------------------------
    def store_step_result(self, step: int, result: Any):
        """
        Store output of a specific step
        """
        logger.info(
            "store_step_result",
            step=step
        )

        self.step_results[step] = result

    # -----------------------------------
    # 🔹 Get Step Result
    # -----------------------------------
    def get_step_result(self, step: int) -> Optional[Any]:
        """
        Retrieve output of a specific step
        """
        return self.step_results.get(step)

    # -----------------------------------
    # 🔹 Store Global State
    # -----------------------------------
    def set(self, key: str, value: Any):
        """
        Store shared state (global memory)
        """
        logger.info(
            "state_set",
            key=key
        )

        self.state[key] = value

    # -----------------------------------
    # 🔹 Get Global State
    # -----------------------------------
    def get(self, key: str, default: Any = None) -> Any:
        """
        Retrieve shared state
        """
        return self.state.get(key, default)

    # -----------------------------------
    # 🔹 Get All Step Results
    # -----------------------------------
    def get_all_results(self) -> Dict[int, Any]:
        return self.step_results

    # -----------------------------------
    # 🔹 Get Full State
    # -----------------------------------
    def get_full_state(self) -> Dict[str, Any]:
        return {
            "state": self.state,
            "steps": self.step_results
        }

    # -----------------------------------
    # 🔹 Reset State
    # -----------------------------------
    def reset(self):
        """
        Clear state (new query/session)
        """
        logger.info("state_reset")

        self.state.clear()
        self.step_results.clear()


# -----------------------------------
# 🔹 Singleton Instance
# -----------------------------------
state_manager = StateManager()