import time

from app.services.embedding_service import EmbeddingService

start = time.time()

embedding_service = EmbeddingService()

print(f"EmbeddingService initialized in {time.time() - start:.2f}s")