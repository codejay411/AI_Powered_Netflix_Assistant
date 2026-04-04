import os
import logging
import structlog

from app.config import settings


# -----------------------------------
# 🔹 Ensure log directory exists
# -----------------------------------
log_file = settings.logging.LOG_FILE
log_dir = os.path.dirname(log_file)

if log_dir and not os.path.exists(log_dir):
    os.makedirs(log_dir, exist_ok=True)


# -----------------------------------
# 🔹 Configure Standard Logging
# -----------------------------------
logging.basicConfig(
    level=settings.logging.LOG_LEVEL,
    format="%(message)s",
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler(log_file)
    ],
)


# -----------------------------------
# 🔹 Configure structlog
# -----------------------------------
structlog.configure(
    processors=[
        structlog.contextvars.merge_contextvars,
        structlog.processors.TimeStamper(fmt="iso"),
        structlog.processors.add_log_level,
        structlog.processors.StackInfoRenderer(),
        structlog.processors.format_exc_info,
        structlog.processors.JSONRenderer(),  # 🔥 JSON logs
    ],
    wrapper_class=structlog.make_filtering_bound_logger(
        logging.getLevelName(settings.logging.LOG_LEVEL)
    ),
    logger_factory=structlog.stdlib.LoggerFactory(),
    cache_logger_on_first_use=True,
)


# -----------------------------------
# 🔹 Logger Factory
# -----------------------------------
def get_logger(name: str):
    """
    Returns structured logger instance
    """
    return structlog.get_logger(name)