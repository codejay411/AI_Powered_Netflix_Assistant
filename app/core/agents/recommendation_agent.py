from typing import Any, Dict

from app.core.llm.llm_provider import llm
from app.utils.logger import get_logger

logger = get_logger(__name__)


# -----------------------------------
# 🔹 Recommendation Agent
# -----------------------------------
class RecommendationAgent:
    """
    Analyzes recommendation system performance
    """

    def __init__(self):
        pass

    # -----------------------------------
    # 🔹 Build Prompt
    # -----------------------------------
    def _build_prompt(self, task: str, data: Any) -> str:
        return f"""
You are a recommendation system analyst.

Analyze the recommendation data and generate insights.

Focus on:
- Click-through rate (CTR)
- Best performing content
- Poor performing recommendations
- Trends or patterns
- A/B testing insights if applicable

Rules:
1. Be concise and business-focused
2. Highlight key metrics
3. Mention improvement suggestions if possible
4. Do NOT repeat raw data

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
        Extract data from previous steps
        """

        steps = context.get("steps", {})

        if not steps:
            logger.warning("no_recommendation_data_found")
            return None

        last_step = max(steps.keys())
        last_output = steps[last_step]

        # If SQL output
        if isinstance(last_output, dict) and "data" in last_output:
            return last_output["data"]

        return last_output

    # -----------------------------------
    # 🔹 Main Run Method
    # -----------------------------------
    def run(self, task: str, context: Dict[str, Any]) -> Any:
        """
        Analyze recommendation system performance
        """

        logger.info(
            "recommendation_agent_started",
            task=task
        )

        try:
            # -----------------------------------
            # 🔹 Extract Data
            # -----------------------------------
            data = self._extract_data(context)

            if not data:
                return {
                    "recommendation_analysis": "No data available for recommendation analysis"
                }

            # -----------------------------------
            # 🔹 Generate Insights
            # -----------------------------------
            prompt = self._build_prompt(task, data)

            analysis = llm.generate(prompt=prompt)

            logger.info("recommendation_analysis_generated")

            return {
                "recommendation_analysis": analysis,
                "records_analyzed": len(data) if isinstance(data, list) else None
            }

        except Exception as e:
            logger.error(
                "recommendation_agent_failed",
                error=str(e),
                task=task
            )
            raise RuntimeError("Recommendation Agent failed") from e