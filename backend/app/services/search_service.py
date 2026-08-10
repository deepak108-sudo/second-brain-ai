import logging
import time

from app.config.settings import settings
from app.schemas.search import (
    SearchRequest,
    SearchResponse,
    SearchResult,
)
from app.services.embedding_service import EmbeddingService
from app.services.vector_service import VectorService

logger = logging.getLogger(__name__)


class SearchService:
    """
    Handles semantic search over indexed documents.
    """

    def __init__(
        self,
        embedding_service: EmbeddingService,
        vector_service: VectorService,
    ) -> None:
        self.embedding_service = embedding_service
        self.vector_service = vector_service

    async def search(
        self,
        request: SearchRequest,
    ) -> SearchResponse:
        """
        Perform semantic search.
        """

        logger.info(
            "Processing search query: '%s'.",
            request.query,
        )

        start_time = time.perf_counter()

        top_k = (
            request.top_k
            if request.top_k is not None
            else settings.search_top_k
        )

        embedding = self.embedding_service.generate_embedding(
            request.query
        )

        logger.info("Generated query embedding.")

        vector_results = self.vector_service.search(
            embedding=embedding,
            top_k=top_k,
        )

        filtered_results = [
            result
            for result in vector_results
            if result.score >= settings.search_score_threshold
        ]

        logger.info(
            "Filtered %d/%d results (threshold=%.2f).",
            len(filtered_results),
            len(vector_results),
            settings.search_score_threshold,
        )

        sorted_results = sorted(
            filtered_results,
            key=lambda result: result.score,
            reverse=True,
        )

        response_results = [
            SearchResult(
                score=result.score,
                document_id=result.document_id,
                filename=result.filename,
                chunk_index=result.chunk_index,
                text=result.text,
            )
            for result in sorted_results
        ]

        elapsed_ms = (
            time.perf_counter() - start_time
        ) * 1000

        logger.info(
            "Semantic search completed in %.2f ms. Returned %d results.",
            elapsed_ms,
            len(response_results),
        )

        return SearchResponse(
            query=request.query,
            total_results=len(response_results),
            results=response_results,
        )