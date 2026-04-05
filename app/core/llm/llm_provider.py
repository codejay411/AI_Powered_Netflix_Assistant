from typing import Optional, Dict, Any
import json
import time

from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage

from app.config import settings
from app.utils.logger import get_logger

logger = get_logger(__name__)


class LLMProvider:
    """
    Unified LLM Provider using LangChain + GROQ
    """

    def __init__(self):
        self.model_name = settings.llm.MODEL_NAME
        self.temperature = settings.llm.TEMPERATURE
        self.max_retries = settings.agent.MAX_RETRIES

        # Initialize ChatGroq
        self.client = ChatGroq(
            groq_api_key=settings.llm.GROQ_API_KEY,
            model_name=self.model_name,
            temperature=self.temperature,
        )

    # -----------------------------------
    # 🔹 Generate Text Response
    # -----------------------------------
    def generate(
        self,
        prompt: str,
        system_prompt: Optional[str] = None,
    ) -> str:
        """
        Generate text response from LLM
        """

        messages = []

        if system_prompt:
            messages.append(SystemMessage(content=system_prompt))

        messages.append(HumanMessage(content=prompt))

        for attempt in range(self.max_retries + 1):
            try:
                logger.info(f"LLM Call | Model: {self.model_name} | Attempt: {attempt+1}")

                response = self.client.invoke(messages)

                output = response.content.strip()

                logger.info("LLM Response received successfully")
                return output

            except Exception as e:
                logger.error(f"LLM Error: {str(e)}")

                if attempt < self.max_retries:
                    wait_time = 2 ** attempt
                    logger.info(f"Retrying in {wait_time} seconds...")
                    time.sleep(wait_time)
                else:
                    raise RuntimeError("LLM request failed after retries") from e

    # -----------------------------------
    # 🔹 Generate JSON Response (Planner)
    # -----------------------------------
    def generate_json(
        self,
        prompt: str,
        system_prompt: Optional[str] = None,
    ) -> Dict[str, Any]:
        """
        Forces LLM to return JSON output
        Used for Planner Agent
        """

        json_instruction = """
        You must return ONLY valid JSON.
        Do not include any explanation or extra text.
        """

        final_system_prompt = (
            f"{system_prompt}\n{json_instruction}" if system_prompt else json_instruction
        )

        response = self.generate(
            prompt=prompt,
            system_prompt=final_system_prompt,
        )

        try:
            return json.loads(response)
        except Exception as e:
            logger.error("JSON Parsing Failed")
            logger.error(f"Raw Response: {response}")
            raise ValueError("Invalid JSON response from LLM") from e


# -----------------------------------
# 🔹 Singleton Instance
# -----------------------------------
llm = LLMProvider()