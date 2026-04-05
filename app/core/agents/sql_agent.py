from typing import Any, Dict

from app.core.llm.llm_provider import llm
from app.core.tools.sql_tool import sql_tool
from app.utils.logger import get_logger

logger = get_logger(__name__)


# -----------------------------------
# 🔹 SQL Agent
# -----------------------------------
class SQLAgent:
    """
    Converts NL → SQL → Executes query
    """

    def __init__(self):
        pass

    # -----------------------------------
    # 🔹 Build Prompt
    # -----------------------------------
    def _build_prompt(self, task: str, context: Dict[str, Any]) -> str:
        """
        Create prompt for SQL generation
        """

        return f"""
You are an expert SQL analyst.

Convert the given task into a valid SQLite SQL query.

Rules:
1. Only generate SQL query
2. Do NOT include explanations
3. Use proper table/column names
4. Use LIMIT 100 if not specified
5. Avoid SELECT * unless necessary

Available Tables:
- users
- movies
- watch_history
- recommendation_logs
- search_logs
- reviews

Task:
"{task}"
"""

    # -----------------------------------
    # 🔹 Extract SQL from LLM Response
    # -----------------------------------
    def _extract_sql(self, response: str) -> str:
        """
        Clean SQL output
        """

        response = response.strip()

        # Remove markdown if present
        if "```" in response:
            response = response.split("```")[1]

        return response.strip()

    # -----------------------------------
    # 🔹 Main Run Method
    # -----------------------------------
    def run(self, task: str, context: Dict[str, Any]) -> Any:
        """
        Execute SQL generation + execution
        """

        logger.info(
            "sql_agent_started",
            task=task
        )

        try:
            # -----------------------------------
            # 🔹 Generate SQL
            # -----------------------------------
            prompt = self._build_prompt(task, context)

            sql_query = llm.generate(prompt=prompt)

            sql_query = self._extract_sql(sql_query)

            logger.info(
                "generated_sql",
                query=sql_query
            )

            # -----------------------------------
            # 🔹 Execute SQL
            # -----------------------------------
            result = sql_tool.execute_safe_query(sql_query)

            logger.info(
                "sql_agent_completed",
                rows=len(result)
            )

            return {
                "query": sql_query,
                "data": result
            }

        except Exception as e:
            logger.error(
                "sql_agent_failed",
                error=str(e),
                task=task
            )
            raise RuntimeError("SQL Agent execution failed") from e