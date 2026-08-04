from contextlib import asynccontextmanager

from app.services.embedding_service import EmbeddingService
from app.services.vector_service import VectorService


@asynccontextmanager
async def lifespan(app):

    print("Application Starting...")

    embedding_service = EmbeddingService()

    vector_service = VectorService()

    vector_service.check_connection()
    vector_service.create_collection()

    app.state.embedding_service = embedding_service
    app.state.vector_service = vector_service

    print("Application Ready")

    yield

    print("Application Shutting Down...")