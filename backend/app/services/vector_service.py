import logging
import uuid

from qdrant_client import QdrantClient
from qdrant_client.models import (
    Distance,
    PointStruct,
    VectorParams,
)

from app.config.settings import settings
from app.schemas.vector import VectorSearchResult

logger = logging.getLogger(__name__)


class VectorService:
    """
    Handles all interactions with the Qdrant vector database.
    """

    def __init__(self) -> None:
        self.client = QdrantClient(
            host=settings.qdrant_host,
            port=settings.qdrant_port,
        )

    def check_connection(self) -> None:
        """
        Verify connectivity with Qdrant.
        """

        self.client.get_collections()

        logger.info(
            "Connected to Qdrant at %s:%s.",
            settings.qdrant_host,
            settings.qdrant_port,
        )

    def is_healthy(self) -> bool:
        """
        Used by the health endpoint.
        """

        try:
            self.client.get_collections()
            return True

        except Exception:
            logger.exception(
                "Qdrant health check failed."
            )
            return False

    def create_collection(self) -> None:
        """
        Create the collection if it does not already exist.
        """

        collections = self.client.get_collections()

        collection_names = {
            collection.name
            for collection in collections.collections
        }

        if settings.qdrant_collection in collection_names:

            logger.info(
                "Collection '%s' already exists.",
                settings.qdrant_collection,
            )

            return

        self.client.create_collection(
            collection_name=settings.qdrant_collection,
            vectors_config=VectorParams(
                size=settings.embedding_dimension,
                distance=Distance.COSINE,
            ),
        )

        logger.info(
            "Created collection '%s'.",
            settings.qdrant_collection,
        )

    def upsert_vectors(
        self,
        document_id: str,
        filename: str,
        chunks: list[str],
        embeddings: list[list[float]],
    ) -> None:
        """
        Store document chunks and embeddings.
        """

        if len(chunks) != len(embeddings):
            raise ValueError(
                "Chunks and embeddings count must match."
            )

        logger.info(
            "Uploading %d vectors for '%s'.",
            len(chunks),
            filename,
        )

        points = [
            PointStruct(
                id=str(uuid.uuid4()),
                vector=embedding,
                payload={
                    "document_id": document_id,
                    "filename": filename,
                    "chunk_index": chunk_index,
                    "text": chunk,
                },
            )
            for chunk_index, (chunk, embedding) in enumerate(
                zip(chunks, embeddings)
            )
        ]

        self.client.upsert(
            collection_name=settings.qdrant_collection,
            points=points,
        )

        logger.info(
            "Successfully stored %d vectors.",
            len(points),
        )

    def search(
        self,
        embedding: list[float],
        top_k: int,
    ) -> list[VectorSearchResult]:
        """
        Perform semantic vector search.
        """

        logger.info(
            "Searching collection '%s' (top_k=%d).",
            settings.qdrant_collection,
            top_k,
        )


        response = self.client.query_points(
            collection_name=settings.qdrant_collection,
            query=embedding,
            limit=top_k,
        )
        """For testing only"""
        print(response.points[0].payload)


        results = [
            VectorSearchResult(
                score=point.score,
                document_id=point.payload["document_id"],
                filename=point.payload["filename"],
                chunk_index=point.payload["chunk_index"],
                text=point.payload["text"],
            )
            for point in response.points
        ]

        logger.info(
            "Retrieved %d/%d matching chunks.",
            len(results),
            top_k,
        )

        return results