import os
from dataclasses import dataclass
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


# -------------------------------
# 🔹 Base Config
# -------------------------------
@dataclass
class BaseConfig:
    APP_NAME: str = os.getenv("APP_NAME", "AI Netflix Agent")
    ENV: str = os.getenv("ENV", "dev")
    DEBUG: bool = os.getenv("DEBUG", "True") == "True"


# -------------------------------
# 🔹 LLM Config (GROQ)
# -------------------------------
@dataclass
class LLMConfig:
    PROVIDER: str = os.getenv("LLM_PROVIDER", "groq")

    GROQ_API_KEY: str = os.getenv("GROQ_API_KEY", "")
    MODEL_NAME: str = os.getenv("MODEL_NAME", "llama-3.1-8b-instant")

    TEMPERATURE: float = float(os.getenv("TEMPERATURE", 0.2))
    MAX_TOKENS: int = int(os.getenv("MAX_TOKENS", 1000))


# -------------------------------
# 🔹 Database Config (SQLite)
# -------------------------------
@dataclass
class DatabaseConfig:
    DB_TYPE: str = os.getenv("DB_TYPE", "sqlite")

    SQLITE_PATH: str = os.getenv("SQLITE_PATH", "data/netflix.db")


# -------------------------------
# 🔹 Vector DB Config (FAISS)
# -------------------------------
@dataclass
class VectorDBConfig:
    VECTOR_DB_TYPE: str = os.getenv("VECTOR_DB_TYPE", "faiss")

    FAISS_INDEX_PATH: str = os.getenv(
        "FAISS_INDEX_PATH",
        "data/embeddings/faiss.index"
    )


# -------------------------------
# 🔹 Agent Config
# -------------------------------
@dataclass
class AgentConfig:
    ENABLE_PARALLEL_EXECUTION: bool = os.getenv("ENABLE_PARALLEL_EXECUTION", "True") == "True"
    MAX_RETRIES: int = int(os.getenv("MAX_RETRIES", 2))
    TIMEOUT_SECONDS: int = int(os.getenv("TIMEOUT_SECONDS", 30))


# -------------------------------
# 🔹 Logging Config
# -------------------------------
@dataclass
class LoggingConfig:
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    LOG_FILE: str = os.getenv("LOG_FILE", "logs/app.log")


# -------------------------------
# 🔹 Unified Settings
# -------------------------------
class Settings:
    def __init__(self):
        self.base = BaseConfig()
        self.llm = LLMConfig()
        self.db = DatabaseConfig()
        self.vector_db = VectorDBConfig()
        self.agent = AgentConfig()
        self.logging = LoggingConfig()


# Singleton instance
settings = Settings()