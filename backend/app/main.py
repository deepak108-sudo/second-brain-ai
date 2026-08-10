from fastapi import FastAPI

from app.core.logging_config import configure_logging
from app.exceptions.handlers import register_exception_handlers
from app.lifespan import lifespan
from app.routes.documents import (
    router as document_router,
)
from app.routes.health import (
    router as health_router,
)
from app.routes.search import (
    router as search_router,
)

configure_logging()

app = FastAPI(
    title="Second Brain AI",
    version="1.0.0",
    lifespan=lifespan,
)

register_exception_handlers(app)

app.include_router(document_router)
app.include_router(health_router)
app.include_router(search_router)