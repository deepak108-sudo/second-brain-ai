import logging

from sentence_transformers import SentenceTransformer

logger = logging.getLogger(__name__)


class EmbeddingService:
    """
    Generates dense vector embeddings using a SentenceTransformer model.
    """

    MODEL_NAME = "BAAI/bge-small-en-v1.5"

    def __init__(self) -> None:
        logger.info(
            "Loading embedding model '%s'.",
            self.MODEL_NAME,
        )

        self.model = SentenceTransformer(self.MODEL_NAME)

        logger.info(
            "Embedding model loaded successfully."
        )

    def generate_embedding(
        self,
        text: str,
    ) -> list[float]:
        """
        Generate an embedding for a single text.
        """

        if not text.strip():
            raise ValueError("Text cannot be empty.")

        return self.generate_embeddings([text])[0]

    def generate_embeddings(
        self,
        texts: list[str],
    ) -> list[list[float]]:
        """
        Generate embeddings for multiple texts.
        """

        if not texts:
            return []

        embeddings = self.model.encode(
            texts,
            normalize_embeddings=True,
        )

        logger.info(
            "Generated %d embeddings.",
            len(texts),
        )

        return embeddings.tolist()