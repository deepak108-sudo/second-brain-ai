from fastapi import Depends, Request

from app.services.document_service import DocumentService
from app.services.embedding_service import EmbeddingService
from app.services.vector_service import VectorService


def get_embedding_service(
    request: Request,
) -> EmbeddingService:
    """
    Return the application-wide EmbeddingService instance.
    """
    return request.app.state.embedding_service


def get_vector_service(
    request: Request,
) -> VectorService:
    """
    Return the application-wide VectorService instance.
    """
    return request.app.state.vector_service


def get_document_service(
    embedding_service: EmbeddingService = Depends(
        get_embedding_service,
    ),
    vector_service: VectorService = Depends(
        get_vector_service,
    ),
) -> DocumentService:
    """
    Create a DocumentService for the current request.
    """
    return DocumentService(
        embedding_service=embedding_service,
        vector_service=vector_service,
    )