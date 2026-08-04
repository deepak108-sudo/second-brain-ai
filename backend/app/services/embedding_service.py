from sentence_transformers import SentenceTransformer


class EmbeddingService:
    """
    Service responsible for generating text embeddings.
    """

    MODEL_NAME = "BAAI/bge-small-en-v1.5"

    def __init__(self):
        print(f"Loading embedding model: {self.MODEL_NAME}")

        self.model = SentenceTransformer(self.MODEL_NAME)

        print("Embedding model loaded successfully.")

    def generate_embedding(self, text: str) -> list[float]:
        embedding = self.model.encode(
            text,
            normalize_embeddings=True
        )

        return embedding.tolist()

    def generate_embeddings(self, texts: list[str]) -> list[list[float]]:
        embeddings = self.model.encode(
            texts,
            normalize_embeddings=True
        )

        return embeddings.tolist()