from typing import List, Dict, Any

from app.core.llm.llm_provider import llm
from app.utils.logger import get_logger

logger = get_logger(__name__)


# -----------------------------------
# 🔹 Supported Agents
# -----------------------------------
AVAILABLE_AGENTS = [
    "sql",
    "nlp",
    "insight",
    "anomaly",
    "recommendation",
    "visualization",
]


# -----------------------------------
# 🔹 Planner Class
# -----------------------------------
class Planner:
    """
    Planner Agent:
    Converts user query → structured execution plan
    """

    def __init__(self):
        pass

    # -----------------------------------
    # 🔹 Build Prompt
    # -----------------------------------
    def _build_prompt(self, user_query: str) -> str:
        return f"""
You are an AI planning agent.

Your job is to break the user query into a sequence of tasks.

Available agents:
- sql → for database queries
- nlp → for text analysis (reviews, search logs)
- insight → for generating insights
- anomaly → for anomaly detection
- recommendation → for recommendation analysis
- visualization → for charts/graphs

Rules:
1. Use only the available agents
2. Keep steps minimal but complete
3. Each step must have:
   - step (int)
   - agent (string)
   - task (string)
4. Output must be a JSON list
5. Do NOT include explanations

User Query:
"{user_query}"
"""

    # -----------------------------------
    # 🔹 Validate Plan
    # -----------------------------------
    def _validate_plan(self, plan: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Ensures plan is valid and safe
        """

        validated_plan = []

        for step in plan:
            if (
                "step" in step
                and "agent" in step
                and "task" in step
                and step["agent"] in AVAILABLE_AGENTS
            ):
                validated_plan.append(step)
            else:
                logger.warning(
                    "invalid_plan_step_removed",
                    step=step
                )

        # Sort steps (important)
        validated_plan = sorted(validated_plan, key=lambda x: x["step"])

        return validated_plan

    # -----------------------------------
    # 🔹 Fallback Plan (if LLM fails)
    # -----------------------------------
    def _fallback_plan(self, user_query: str) -> List[Dict[str, Any]]:
        logger.warning("fallback_plan_triggered", query=user_query)

        return [
            {
                "step": 1,
                "agent": "sql",
                "task": f"Fetch relevant data for query: {user_query}",
            },
            {
                "step": 2,
                "agent": "insight",
                "task": "Generate insights from retrieved data",
            },
        ]

    # -----------------------------------
    # 🔹 Main Plan Function
    # -----------------------------------
    def create_plan(self, user_query: str) -> List[Dict[str, Any]]:
        """
        Main entry point
        """

        logger.info("planner_started", query=user_query)

        prompt = self._build_prompt(user_query)

        try:
            plan = llm.generate_json(prompt=prompt)

            logger.info("raw_plan_generated", plan=plan)

            validated_plan = self._validate_plan(plan)

            if not validated_plan:
                raise ValueError("Empty or invalid plan")

            logger.info("validated_plan", plan=validated_plan)

            return validated_plan

        except Exception as e:
            logger.error(
                "planner_failed",
                error=str(e),
                query=user_query
            )

            return self._fallback_plan(user_query)


# -----------------------------------
# 🔹 Singleton Instance
# -----------------------------------
planner = Planner()