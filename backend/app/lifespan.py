import logging
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.services.embedding_service import EmbeddingService
from app.services.vector_service import VectorService

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(
    app: FastAPI,
) -> AsyncIterator[None]:
    """
    Initialize application-wide services during startup
    and perform cleanup during shutdown.
    """

    logger.info("Application starting.")

    embedding_service = EmbeddingService()

    vector_service = VectorService()

    vector_service.check_connection()
    vector_service.create_collection()

    app.state.embedding_service = embedding_service
    app.state.vector_service = vector_service

    logger.info("Application ready.")

    try:
        yield
    finally:
        logger.info("Application shutting down.")