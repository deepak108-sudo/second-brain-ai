import uuid

from qdrant_client import QdrantClient
from qdrant_client.models import (
    Distance,
    PointStruct,
    VectorParams,
)

from app.config.settings import settings


class VectorService:
    def __init__(self):
        self.client = QdrantClient(
            host=settings.qdrant_host,
            port=settings.qdrant_port,
        )

    def check_connection(self):
        collections = self.client.get_collections()

        print("✅ Connected to Qdrant")
        print(collections)

    def create_collection(self):
        collections = self.client.get_collections()

        collection_names = [
            collection.name
            for collection in collections.collections
        ]

        if settings.qdrant_collection in collection_names:
            print("✅ Collection already exists")
            return

        self.client.create_collection(
            collection_name=settings.qdrant_collection,
            vectors_config=VectorParams(
                size=settings.embedding_dimension,
                distance=Distance.COSINE,
            ),
        )

        print("✅ Collection created")

    def upsert_vectors(
        self,
        document_id: str,
        filename: str,
        chunks: list[str],
        embeddings: list[list[float]],
    ):
        """
        Store all chunks of one document in Qdrant.
        """

        if len(chunks) != len(embeddings):
            raise ValueError(
                "Chunks and embeddings count must be equal."
            )

        points = []

        for chunk_index, (chunk, embedding) in enumerate(
            zip(chunks, embeddings)
        ):

            point = PointStruct(
                id=str(uuid.uuid4()),

                vector=embedding,

                payload={
                    "document_id": document_id,
                    "filename": filename,
                    "chunk_index": chunk_index,
                    "text": chunk,
                },
            )

            points.append(point)

        self.client.upsert(
            collection_name=settings.qdrant_collection,
            points=points,
        )

        print(f"✅ Stored {len(points)} vectors")