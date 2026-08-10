from fastapi import Depends, Request

from app.services.document_service import DocumentService
from app.services.embedding_service import EmbeddingService
from app.services.search_service import SearchService
from app.services.vector_service import VectorService


def get_embedding_service(
    request: Request,
) -> EmbeddingService:
    """
    Return the singleton EmbeddingService.
    """
    return request.app.state.embedding_service


def get_vector_service(
    request: Request,
) -> VectorService:
    """
    Return the singleton VectorService.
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
    Build a DocumentService.
    """

    return DocumentService(
        embedding_service=embedding_service,
        vector_service=vector_service,
    )


def get_search_service(
    embedding_service: EmbeddingService = Depends(
        get_embedding_service,
    ),
    vector_service: VectorService = Depends(
        get_vector_service,
    ),
) -> SearchService:
    """
    Build a SearchService.
    """

    return SearchService(
        embedding_service=embedding_service,
        vector_service=vector_service,
    )