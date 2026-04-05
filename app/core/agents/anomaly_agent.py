from typing import Any, Dict

from app.core.llm.llm_provider import llm
from app.utils.logger import get_logger

logger = get_logger(__name__)


# -----------------------------------
# 🔹 Anomaly Agent
# -----------------------------------
class AnomalyAgent:
    """
    Detects anomalies in data
    """

    def __init__(self):
        pass

    # -----------------------------------
    # 🔹 Build Prompt
    # -----------------------------------
    def _build_prompt(self, task: str, data: Any) -> str:
        return f"""
You are a data analyst specialized in anomaly detection.

Analyze the given data and identify any anomalies.

Capabilities:
- Detect spikes or drops
- Identify unusual patterns
- Highlight outliers

Rules:
1. Be concise
2. Clearly mention anomalies if found
3. If no anomaly, explicitly say "No significant anomalies detected"
4. Focus on meaningful insights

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
            logger.warning("no_data_for_anomaly_detection")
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
        Perform anomaly detection
        """

        logger.info(
            "anomaly_agent_started",
            task=task
        )

        try:
            # -----------------------------------
            # 🔹 Extract Data
            # -----------------------------------
            data = self._extract_data(context)

            if not data:
                return {
                    "anomaly_analysis": "No data available for anomaly detection"
                }

            # -----------------------------------
            # 🔹 Generate Analysis
            # -----------------------------------
            prompt = self._build_prompt(task, data)

            analysis = llm.generate(prompt=prompt)

            logger.info("anomaly_analysis_generated")

            return {
                "anomaly_analysis": analysis,
                "records_analyzed": len(data) if isinstance(data, list) else None
            }

        except Exception as e:
            logger.error(
                "anomaly_agent_failed",
                error=str(e),
                task=task
            )
            raise RuntimeError("Anomaly Agent failed") from e