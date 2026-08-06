import logging
import uuid

from qdrant_client import QdrantClient
from qdrant_client.models import (
    Distance,
    PointStruct,
    VectorParams,
)

from app.config.settings import settings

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
        Verify connectivity with the Qdrant server during application startup.
        """

        self.client.get_collections()

        logger.info(
            "Connected to Qdrant at %s:%s.",
            settings.qdrant_host,
            settings.qdrant_port,
        )

    def is_healthy(self) -> bool:
        """
        Check whether the Qdrant server is reachable.

        Used by the health endpoint.
        """

        try:
            self.client.get_collections()
            return True

        except Exception:
            logger.exception("Qdrant health check failed.")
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
        Store document chunks and their embeddings in Qdrant.
        """

        if len(chunks) != len(embeddings):
            raise ValueError(
                "Chunks and embeddings count must be equal."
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
