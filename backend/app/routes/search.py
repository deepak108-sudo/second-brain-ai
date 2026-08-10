from fastapi import (
    APIRouter,
    Depends,
    status,
)

from app.dependencies.services import (
    get_search_service,
)
from app.schemas.search import (
    SearchRequest,
    SearchResponse,
)
from app.services.search_service import (
    SearchService,
)

router = APIRouter(
    prefix="/search",
    tags=["Search"],
)


@router.post(
    "",
    response_model=SearchResponse,
    status_code=status.HTTP_200_OK,
    summary="Semantic Search",
    description=(
        "Retrieve the most relevant document chunks "
        "using vector similarity search."
    ),
)
async def search(
    request: SearchRequest,
    search_service: SearchService = Depends(
        get_search_service,
    ),
) -> SearchResponse:
    """
    Perform semantic search across indexed documents.
    """

    return await search_service.search(request)