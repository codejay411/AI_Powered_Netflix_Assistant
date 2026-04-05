from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes.query_routes import router as query_router
from app.config import settings
from app.utils.logger import get_logger

logger = get_logger(__name__)


# -----------------------------------
# 🔹 Create FastAPI App
# -----------------------------------
app = FastAPI(
    title=settings.base.APP_NAME,
    version="1.0.0",
    description="Agentic AI SQL Assistant for Netflix Dataset"
)


# -----------------------------------
# 🔹 CORS Configuration
# -----------------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Change in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# -----------------------------------
# 🔹 Include Routes
# -----------------------------------
app.include_router(query_router, prefix="/api")


# -----------------------------------
# 🔹 Root Endpoint
# -----------------------------------
@app.get("/")
def root():
    logger.info("root_endpoint_called")
    return {
        "message": f"{settings.base.APP_NAME} is running 🚀"
    }


# -----------------------------------
# 🔹 Startup Event
# -----------------------------------
@app.on_event("startup")
def startup_event():
    logger.info("application_started", app_name=settings.base.APP_NAME)


# -----------------------------------
# 🔹 Shutdown Event
# -----------------------------------
@app.on_event("shutdown")
def shutdown_event():
    logger.info("application_stopped")