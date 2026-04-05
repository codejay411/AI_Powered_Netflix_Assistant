from typing import Any, Dict

from app.core.llm.llm_provider import llm
from app.utils.logger import get_logger

logger = get_logger(__name__)


# -----------------------------------
# 🔹 Insight Agent
# -----------------------------------
class InsightAgent:
    """
    Generates insights from data using LLM
    """

    def __init__(self):
        pass

    # -----------------------------------
    # 🔹 Build Prompt
    # -----------------------------------
    def _build_prompt(self, task: str, data: Any) -> str:
        return f"""
You are a senior data analyst.

Your job is to analyze the given data and generate meaningful insights.

Rules:
1. Be concise and clear
2. Highlight trends, patterns, or anomalies
3. Do NOT repeat raw data unnecessarily
4. Use simple business language

Task:
"{task}"

Data:
{data}
"""

    # -----------------------------------
    # 🔹 Extract Data from Context
    # -----------------------------------
    def _extract_data(self, context: Dict[str, Any]) -> Any:
        """
        Get latest step result (usually SQL output)
        """

        steps = context.get("steps", {})

        if not steps:
            logger.warning("no_previous_data_found")
            return None

        # Get last step output
        last_step = max(steps.keys())
        last_output = steps[last_step]

        # If SQL Agent output
        if isinstance(last_output, dict) and "data" in last_output:
            return last_output["data"]

        return last_output

    # -----------------------------------
    # 🔹 Main Run Method
    # -----------------------------------
    def run(self, task: str, context: Dict[str, Any]) -> Any:
        """
        Generate insights from previous step data
        """

        logger.info(
            "insight_agent_started",
            task=task
        )

        try:
            # -----------------------------------
            # 🔹 Extract Data
            # -----------------------------------
            data = self._extract_data(context)

            if not data:
                return {
                    "insight": "No data available to generate insights"
                }

            # -----------------------------------
            # 🔹 Generate Insights
            # -----------------------------------
            prompt = self._build_prompt(task, data)

            insight = llm.generate(prompt=prompt)

            logger.info("insight_generated")

            return {
                "insight": insight,
                "data_summary_count": len(data) if isinstance(data, list) else None
            }

        except Exception as e:
            logger.error(
                "insight_agent_failed",
                error=str(e),
                task=task
            )
            raise RuntimeError("Insight Agent failed") from e