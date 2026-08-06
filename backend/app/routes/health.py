from fastapi import APIRouter, Depends, status

from app.dependencies.services import (
    get_embedding_service,
    get_vector_service,
)
from app.services.embedding_service import EmbeddingService
from app.services.vector_service import VectorService

router = APIRouter(
    prefix="/health",
    tags=["Health"],
)


@router.get(
    "",
    status_code=status.HTTP_200_OK,
)
async def health_check(
    embedding_service: EmbeddingService = Depends(
        get_embedding_service,
    ),
    vector_service: VectorService = Depends(
        get_vector_service,
    ),
):
    """
    Check application health.
    """

    qdrant_connected = vector_service.is_healthy()

    return {
        "status": (
            "healthy"
            if qdrant_connected
            else "unhealthy"
        ),
        "services": {
            "embedding_model": embedding_service.MODEL_NAME,
            "vector_database": (
                "connected"
                if qdrant_connected
                else "disconnected"
            ),
        },
    }