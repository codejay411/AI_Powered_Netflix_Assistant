from typing import Any, Dict

from app.core.llm.llm_provider import llm
from app.utils.logger import get_logger

logger = get_logger(__name__)


# -----------------------------------
# 🔹 NLP Agent
# -----------------------------------
class NLPAgent:
    """
    Handles text analysis tasks:
    - Sentiment analysis
    - Keyword extraction
    - Search optimization
    """

    def __init__(self):
        pass

    # -----------------------------------
    # 🔹 Build Prompt
    # -----------------------------------
    def _build_prompt(self, task: str, text_data: Any) -> str:
        return f"""
You are an NLP expert.

Analyze the given text data based on the task.

Capabilities:
- Sentiment analysis (positive, negative, neutral)
- Keyword extraction
- Identify common issues
- Detect patterns

Rules:
1. Be concise
2. Focus on key insights
3. Avoid repeating raw text
4. Output clear structured explanation

Task:
"{task}"

Text Data:
{text_data}
"""

    # -----------------------------------
    # 🔹 Extract Text Data from Context
    # -----------------------------------
    def _extract_text(self, context: Dict[str, Any]) -> Any:
        """
        Extract text data from previous steps
        """

        steps = context.get("steps", {})

        if not steps:
            logger.warning("no_text_data_found")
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
        Perform NLP analysis
        """

        logger.info(
            "nlp_agent_started",
            task=task
        )

        try:
            # -----------------------------------
            # 🔹 Extract Text Data
            # -----------------------------------
            text_data = self._extract_text(context)

            if not text_data:
                return {
                    "analysis": "No text data available for NLP analysis"
                }

            # -----------------------------------
            # 🔹 Generate NLP Insights
            # -----------------------------------
            prompt = self._build_prompt(task, text_data)

            analysis = llm.generate(prompt=prompt)

            logger.info("nlp_analysis_generated")

            return {
                "analysis": analysis,
                "records_analyzed": len(text_data) if isinstance(text_data, list) else None
            }

        except Exception as e:
            logger.error(
                "nlp_agent_failed",
                error=str(e),
                task=task
            )
            raise RuntimeError("NLP Agent failed") from e