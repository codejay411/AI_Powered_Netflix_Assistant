import os

# Folder structure (relative to current directory)
folders = [
    "app/routes",
    "app/core/orchestrator",
    "app/core/agents",
    "app/core/llm/prompt_templates",
    "app/core/tools",
    "app/core/memory",
    "app/services",
    "app/utils",

    "data/raw",
    "data/processed",
    "data/embeddings",

    "models/sentiment_model",
    "models/anomaly_model",
    "models/embeddings_model",

    "notebooks",

    "tests",

    "configs",

    "scripts",

    "logs"
]

# File structure
files = [
    "app/main.py",
    "app/config.py",

    "app/routes/query_routes.py",

    "app/core/orchestrator/planner.py",
    "app/core/orchestrator/executor.py",
    "app/core/orchestrator/router.py",
    "app/core/orchestrator/state_manager.py",

    "app/core/agents/sql_agent.py",
    "app/core/agents/nlp_agent.py",
    "app/core/agents/insight_agent.py",
    "app/core/agents/anomaly_agent.py",
    "app/core/agents/recommendation_agent.py",
    "app/core/agents/visualization_agent.py",

    "app/core/llm/llm_provider.py",
    "app/core/llm/prompt_templates/planner_prompt.txt",
    "app/core/llm/prompt_templates/sql_prompt.txt",
    "app/core/llm/prompt_templates/insight_prompt.txt",
    "app/core/llm/prompt_templates/explanation_prompt.txt",

    "app/core/tools/sql_tool.py",
    "app/core/tools/vector_store.py",
    "app/core/tools/embedding.py",
    "app/core/tools/chart_tool.py",

    "app/core/memory/conversation_memory.py",
    "app/core/memory/session_state.py",

    "app/services/query_service.py",
    "app/services/analytics_service.py",
    "app/services/report_service.py",

    "app/utils/logger.py",
    "app/utils/helpers.py",
    "app/utils/validators.py",

    "data/raw/users.csv",
    "data/raw/movies.csv",
    "data/raw/watch_history.csv",
    "data/raw/recommendation_logs.csv",
    "data/raw/search_logs.csv",
    "data/raw/reviews.csv",

    "notebooks/eda.ipynb",
    "notebooks/anomaly_detection.ipynb",
    "notebooks/sentiment_analysis.ipynb",

    "tests/test_sql_agent.py",
    "tests/test_planner.py",
    "tests/test_pipeline.py",

    "configs/db_config.yaml",
    "configs/model_config.yaml",
    "configs/agent_config.yaml",

    "scripts/load_data.py",
    "scripts/preprocess.py",
    "scripts/generate_embeddings.py",

    "logs/app.log",

    "requirements.txt",
    "Dockerfile",
    "README.md",
    ".env"
]


def create_structure():
    # Create folders
    for folder in folders:
        os.makedirs(folder, exist_ok=True)

    # Create files
    for file in files:
        folder = os.path.dirname(file)

        if folder and not os.path.exists(folder):
            os.makedirs(folder, exist_ok=True)

        if not os.path.exists(file):
            with open(file, "w") as f:
                pass  # Create empty file

    print("✅ Project structure created successfully in current directory!")


if __name__ == "__main__":
    create_structure()