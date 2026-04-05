import sqlite3
from typing import List, Dict, Any

from app.config import settings
from app.utils.logger import get_logger

logger = get_logger(__name__)


# -----------------------------------
# 🔹 SQL Tool Class
# -----------------------------------
class SQLTool:
    """
    Handles execution of SQL queries on SQLite database
    """

    def __init__(self):
        self.db_path = settings.db.SQLITE_PATH

    # -----------------------------------
    # 🔹 Get DB Connection
    # -----------------------------------
    def _get_connection(self):
        try:
            conn = sqlite3.connect(self.db_path)
            conn.row_factory = sqlite3.Row  # Return rows as dict-like
            return conn
        except Exception as e:
            logger.error(
                "db_connection_failed",
                error=str(e),
                db_path=self.db_path
            )
            raise

    # -----------------------------------
    # 🔹 Execute Query
    # -----------------------------------
    def execute_query(self, query: str) -> List[Dict[str, Any]]:
        """
        Execute SQL query and return results
        """

        logger.info(
            "sql_query_execution_started",
            query=query
        )

        conn = None

        try:
            conn = self._get_connection()
            cursor = conn.cursor()

            cursor.execute(query)

            rows = cursor.fetchall()

            # Convert rows to list of dict
            results = [dict(row) for row in rows]

            logger.info(
                "sql_query_execution_success",
                row_count=len(results)
            )

            return results

        except Exception as e:
            logger.error(
                "sql_query_execution_failed",
                query=query,
                error=str(e)
            )
            raise RuntimeError("SQL execution failed") from e

        finally:
            if conn:
                conn.close()

    # -----------------------------------
    # 🔹 Execute Query with Limit (Safe Mode)
    # -----------------------------------
    def execute_safe_query(self, query: str, limit: int = 100) -> List[Dict[str, Any]]:
        """
        Adds LIMIT to prevent large outputs
        """

        safe_query = f"""
        SELECT * FROM (
            {query}
        ) LIMIT {limit}
        """

        return self.execute_query(safe_query)


# -----------------------------------
# 🔹 Singleton Instance
# -----------------------------------
sql_tool = SQLTool()