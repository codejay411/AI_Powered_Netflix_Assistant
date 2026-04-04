# AI_Powered_Netflix_Assistant

## Project Fodler Architecture

AI-Netflix-Agent/
│
├── app/                          # Main application layer
│   ├── main.py                   # Entry point (FastAPI / Streamlit)
│   ├── config.py                 # Global configs (API keys, DB, model)
│   ├── routes/                   # API routes
│   │   └── query_routes.py
│   │
│   ├── core/                     # Core system logic
│   │   ├── orchestrator/         # Planner-Executor logic
│   │   │   ├── planner.py        # Planner agent
│   │   │   ├── executor.py       # Executes plan steps
│   │   │   ├── router.py         # Routes tasks to agents
│   │   │   └── state_manager.py  # Memory/state handling
│   │   │
│   │   ├── agents/               # All executor agents
│   │   │   ├── sql_agent.py
│   │   │   ├── nlp_agent.py
│   │   │   ├── insight_agent.py
│   │   │   ├── anomaly_agent.py
│   │   │   ├── recommendation_agent.py
│   │   │   └── visualization_agent.py
│   │   │
│   │   ├── llm/                  # LLM-related logic
│   │   │   ├── llm_provider.py   # OpenAI / local LLM wrapper
│   │   │   ├── prompt_templates/
│   │   │   │   ├── planner_prompt.txt
│   │   │   │   ├── sql_prompt.txt
│   │   │   │   ├── insight_prompt.txt
│   │   │   │   └── explanation_prompt.txt
│   │   │
│   │   ├── tools/                # Tools used by agents
│   │   │   ├── sql_tool.py       # Query execution
│   │   │   ├── vector_store.py   # FAISS / Pinecone
│   │   │   ├── embedding.py
│   │   │   └── chart_tool.py
│   │   │
│   │   ├── memory/               # Conversation + state memory
│   │   │   ├── conversation_memory.py
│   │   │   └── session_state.py
│   │
│   ├── services/                 # Business logic layer
│   │   ├── query_service.py
│   │   ├── analytics_service.py
│   │   └── report_service.py
│   │
│   ├── utils/                    # Utility functions
│   │   ├── logger.py
│   │   ├── helpers.py
│   │   └── validators.py
│
├── data/                         # Raw + processed datasets
│   ├── raw/
│   │   ├── users.csv
│   │   ├── movies.csv
│   │   ├── watch_history.csv
│   │   ├── recommendation_logs.csv
│   │   ├── search_logs.csv
│   │   └── reviews.csv
│   │
│   ├── processed/                # Cleaned data
│   └── embeddings/               # Vector DB storage
│
├── models/                       # ML models
│   ├── sentiment_model/
│   ├── anomaly_model/
│   └── embeddings_model/
│
├── notebooks/                    # EDA + experimentation
│   ├── eda.ipynb
│   ├── anomaly_detection.ipynb
│   └── sentiment_analysis.ipynb
│
├── tests/                        # Unit + integration tests
│   ├── test_sql_agent.py
│   ├── test_planner.py
│   └── test_pipeline.py
│
├── configs/                      # YAML/JSON configs
│   ├── db_config.yaml
│   ├── model_config.yaml
│   └── agent_config.yaml
│
├── scripts/                      # Utility scripts
│   ├── load_data.py
│   ├── preprocess.py
│   └── generate_embeddings.py
│
├── logs/                         # Logs
│   └── app.log
│
├── requirements.txt
├── Dockerfile
├── README.md
└── .env