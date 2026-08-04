from fastapi import FastAPI

from app.lifespan import lifespan
from app.routes.documents import router as document_router

app = FastAPI(
    title="Second Brain AI",
    version="1.0.0",
    lifespan=lifespan,
)

app.include_router(document_router)