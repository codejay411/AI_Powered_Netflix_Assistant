import os
import uuid
from typing import List, Dict, Any

import matplotlib.pyplot as plt

from app.utils.logger import get_logger

logger = get_logger(__name__)


# -----------------------------------
# 🔹 Chart Tool
# -----------------------------------
class ChartTool:
    """
    Generates charts using matplotlib
    """

    def __init__(self):
        self.output_dir = "data/charts"
        os.makedirs(self.output_dir, exist_ok=True)

    # -----------------------------------
    # 🔹 Create Chart
    # -----------------------------------
    def create_chart(
        self,
        data: List[Dict[str, Any]],
        chart_config: Dict[str, Any]
    ) -> str:
        """
        Generate chart and save as image
        """

        logger.info("chart_creation_started", config=chart_config)

        try:
            chart_type = chart_config.get("chart_type")
            x_axis = chart_config.get("x_axis")
            y_axis = chart_config.get("y_axis")

            if not data or not x_axis or not y_axis:
                raise ValueError("Invalid data or chart configuration")

            x_values = [row.get(x_axis) for row in data]
            y_values = [row.get(y_axis) for row in data]

            plt.figure()

            # -----------------------------------
            # 🔹 Chart Types
            # -----------------------------------
            if chart_type == "bar":
                plt.bar(x_values, y_values)

            elif chart_type == "line":
                plt.plot(x_values, y_values)

            elif chart_type == "pie":
                plt.pie(y_values, labels=x_values, autopct="%1.1f%%")

            elif chart_type == "histogram":
                plt.hist(y_values)

            else:
                raise ValueError(f"Unsupported chart type: {chart_type}")

            plt.xlabel(x_axis)
            plt.ylabel(y_axis)
            plt.title(f"{chart_type.capitalize()} Chart")

            # -----------------------------------
            # 🔹 Save Chart
            # -----------------------------------
            file_name = f"{uuid.uuid4().hex}.png"
            file_path = os.path.join(self.output_dir, file_name)

            plt.savefig(file_path)
            plt.close()

            logger.info("chart_created_successfully", path=file_path)

            return file_path

        except Exception as e:
            logger.error(
                "chart_creation_failed",
                error=str(e)
            )
            raise RuntimeError("Chart creation failed") from e


# -----------------------------------
# 🔹 Singleton Instance
# -----------------------------------
chart_tool = ChartTool()