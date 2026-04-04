from typing import List, Dict, Any

from app.utils.logger import get_logger
from app.core.orchestrator.router import router
from app.core.orchestrator.state_manager import StateManager

logger = get_logger(__name__)


# -----------------------------------
# 🔹 Executor Class
# -----------------------------------
class Executor:
    """
    Executes planner-generated steps
    """

    def __init__(self):
        self.state_manager = StateManager()

    # -----------------------------------
    # 🔹 Execute Plan
    # -----------------------------------
    def execute(self, plan: List[Dict[str, Any]]) -> Any:
        """
        Executes the full plan step-by-step
        """

        logger.info("execution_started", total_steps=len(plan))

        final_output = None

        for step_data in plan:
            step_number = step_data.get("step")
            agent_name = step_data.get("agent")
            task = step_data.get("task")

            logger.info(
                "executing_step",
                step=step_number,
                agent=agent_name,
                task=task
            )

            try:
                # -----------------------------------
                # 🔹 Get Agent
                # -----------------------------------
                agent = router.get_agent(agent_name)

                # -----------------------------------
                # 🔹 Get Previous Context
                # -----------------------------------
                context = self.state_manager.get_full_state()

                # -----------------------------------
                # 🔹 Execute Agent
                # -----------------------------------
                result = agent.run(task=task, context=context)

                # -----------------------------------
                # 🔹 Store Result
                # -----------------------------------
                self.state_manager.store_step_result(step_number, result)

                final_output = result

                logger.info(
                    "step_completed",
                    step=step_number,
                    agent=agent_name
                )

            except Exception as e:
                logger.error(
                    "step_failed",
                    step=step_number,
                    agent=agent_name,
                    error=str(e)
                )
                raise RuntimeError(f"Execution failed at step {step_number}") from e

        logger.info("execution_completed")

        return final_output

    # -----------------------------------
    # 🔹 Execute with Reset (New Query)
    # -----------------------------------
    def run(self, plan: List[Dict[str, Any]]) -> Any:
        """
        Wrapper for fresh execution
        """
        self.state_manager.reset()
        return self.execute(plan)


# -----------------------------------
# 🔹 Singleton Instance
# -----------------------------------
executor = Executor()