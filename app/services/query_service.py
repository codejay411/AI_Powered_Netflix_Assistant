from typing import Any, Dict

from app.core.orchestrator.planner import planner
from app.core.orchestrator.executor import executor
from app.utils.logger import get_logger

logger = get_logger(__name__)


# -----------------------------------
# 🔹 Query Service
# -----------------------------------
class QueryService:
    """
    Main service to handle user queries
    """

    def __init__(self):
        pass

    # -----------------------------------
    # 🔹 Process Query
    # -----------------------------------
    def process_query(self, user_query: str) -> Dict[str, Any]:
        """
        End-to-end pipeline:
        Query → Plan → Execute → Response
        """

        logger.info(
            "query_received",
            query=user_query
        )

        try:
            # -----------------------------------
            # 🔹 Step 1: Create Plan
            # -----------------------------------
            plan = planner.create_plan(user_query)

            logger.info(
                "plan_created",
                plan=plan
            )

            # -----------------------------------
            # 🔹 Step 2: Execute Plan
            # -----------------------------------
            result = executor.run(plan)

            logger.info(
                "execution_result",
                result=result
            )

            # -----------------------------------
            # 🔹 Step 3: Format Response
            # -----------------------------------
            response = {
                "status": "success",
                "query": user_query,
                "plan": plan,
                "result": result
            }

            return response

        except Exception as e:
            logger.error(
                "query_processing_failed",
                query=user_query,
                error=str(e)
            )

            return {
                "status": "error",
                "query": user_query,
                "error": str(e)
            }


# -----------------------------------
# 🔹 Singleton Instance
# -----------------------------------
query_service = QueryService()