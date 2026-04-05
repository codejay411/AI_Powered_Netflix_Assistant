from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.services.query_service import query_service
from app.utils.logger import get_logger

logger = get_logger(__name__)

router = APIRouter()


# -----------------------------------
# 🔹 Request Schema
# -----------------------------------
class QueryRequest(BaseModel):
    query: str


# -----------------------------------
# 🔹 Health Check
# -----------------------------------
@router.get("/health")
def health_check():
    return {"status": "ok"}


# -----------------------------------
# 🔹 Main Query Endpoint
# -----------------------------------
@router.post("/query")
def process_query(request: QueryRequest):
    """
    Main API endpoint for user queries
    """

    logger.info(
        "api_request_received",
        query=request.query
    )

    try:
        response = query_service.process_query(request.query)

        if response.get("status") == "error":
            raise HTTPException(status_code=500, detail=response.get("error"))

        return response

    except Exception as e:
        logger.error(
            "api_request_failed",
            error=str(e)
        )
        raise HTTPException(status_code=500, detail="Internal Server Error")