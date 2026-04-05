from typing import Any, Dict

from app.core.llm.llm_provider import llm
from app.utils.logger import get_logger

logger = get_logger(__name__)


# -----------------------------------
# 🔹 Visualization Agent
# -----------------------------------
class VisualizationAgent:
    """
    Suggests chart type and structure for visualization
    """

    def __init__(self):
        pass

    # -----------------------------------
    # 🔹 Build Prompt
    # -----------------------------------
    def _build_prompt(self, task: str, data: Any) -> str:
        return f"""
You are a data visualization expert.

Analyze the given data and suggest the best visualization.

Return ONLY JSON in this format:
{{
  "chart_type": "bar/line/pie/histogram",
  "x_axis": "column_name",
  "y_axis": "column_name",
  "reason": "why this chart is suitable"
}}

Rules:
1. Choose chart based on data type:
   - categorical → bar/pie
   - time series → line
   - distribution → histogram
2. Do NOT include extra text
3. Ensure valid JSON output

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
            logger.warning("no_data_for_visualization")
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
        Generate visualization suggestion
        """

        logger.info(
            "visualization_agent_started",
            task=task
        )

        try:
            # -----------------------------------
            # 🔹 Extract Data
            # -----------------------------------
            data = self._extract_data(context)

            if not data:
                return {
                    "visualization": "No data available for visualization"
                }

            # -----------------------------------
            # 🔹 Generate Visualization Plan
            # -----------------------------------
            prompt = self._build_prompt(task, data)

            visualization_plan = llm.generate_json(prompt=prompt)

            logger.info("visualization_generated")

            return {
                "visualization": visualization_plan,
                "data_points": len(data) if isinstance(data, list) else None
            }

        except Exception as e:
            logger.error(
                "visualization_agent_failed",
                error=str(e),
                task=task
            )
            raise RuntimeError("Visualization Agent failed") from e