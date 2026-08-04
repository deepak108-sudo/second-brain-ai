import time
from backend.app.services.service_container_old import embedding_service

print("=" * 50)

start = time.time()
embedding_service.generate_embedding("Hello World")
print(f"First embedding: {time.time() - start:.3f} sec")

start = time.time()
embedding_service.generate_embedding("How are you?")
print(f"Second embedding: {time.time() - start:.3f} sec")

start = time.time()
embedding_service.generate_embedding("FastAPI is awesome")
print(f"Third embedding: {time.time() - start:.3f} sec")