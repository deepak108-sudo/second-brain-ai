from app.services.vector_service import VectorService

vector_service = VectorService()

vector_service.check_connection()

vector_service.create_collection()

chunks = [
    "Machine learning is amazing.",
    "Deep learning uses neural networks."
]

embeddings = [
    [0.1] * 384,
    [0.2] * 384,
]

vector_service.upsert_vectors(
    chunks,
    embeddings,
)