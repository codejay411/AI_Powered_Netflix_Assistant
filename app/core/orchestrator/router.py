from typing import Dict, Type

from app.utils.logger import get_logger

# Import all agents
from app.core.agents.sql_agent import SQLAgent
from app.core.agents.nlp_agent import NLPAgent
from app.core.agents.insight_agent import InsightAgent
from app.core.agents.anomaly_agent import AnomalyAgent
from app.core.agents.recommendation_agent import RecommendationAgent
from app.core.agents.visualization_agent import VisualizationAgent

logger = get_logger(__name__)


# -----------------------------------
# 🔹 Agent Registry
# -----------------------------------
AGENT_REGISTRY: Dict[str, Type] = {
    "sql": SQLAgent,
    "nlp": NLPAgent,
    "insight": InsightAgent,
    "anomaly": AnomalyAgent,
    "recommendation": RecommendationAgent,
    "visualization": VisualizationAgent,
}


# -----------------------------------
# 🔹 Router Class
# -----------------------------------
class Router:
    """
    Maps agent name → actual agent instance
    """

    def __init__(self):
        self.registry = AGENT_REGISTRY

    # -----------------------------------
    # 🔹 Get Agent Instance
    # -----------------------------------
    def get_agent(self, agent_name: str):
        """
        Returns agent instance based on name
        """

        agent_name = agent_name.lower()

        if agent_name not in self.registry:
            logger.error(
                "unknown_agent_requested",
                agent=agent_name
            )
            raise ValueError(f"Unknown agent: {agent_name}")

        logger.info(
            "agent_routed",
            agent=agent_name
        )

        return self.registry[agent_name]()  # Instantiate agent

    # -----------------------------------
    # 🔹 List Available Agents
    # -----------------------------------
    def list_agents(self):
        return list(self.registry.keys())


# -----------------------------------
# 🔹 Singleton Instance
# -----------------------------------
router = Router()