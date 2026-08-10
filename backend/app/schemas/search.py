from pydantic import BaseModel, Field


class SearchRequest(BaseModel):
    """
    Request model for semantic search.
    """

    query: str = Field(
        ...,
        min_length=1,
        description="Natural language search query.",
        examples=[
            "Explain SOLID Principles",
        ],
    )

    top_k: int | None = Field(
        default=None,
        ge=1,
        le=20,
        description=(
            "Maximum number of search results to return. "
            "If omitted, the application default is used."
        ),
    )


class SearchResult(BaseModel):
    """
    Represents a single semantic search result.
    """

    score: float = Field(
        ...,
        description="Cosine similarity score.",
    )

    document_id: str = Field(
        ...,
        description="Unique document identifier.",
    )

    filename: str = Field(
        ...,
        description="Source document filename.",
    )

    chunk_index: int = Field(
        ...,
        description="Chunk index within the document.",
    )

    text: str = Field(
        ...,
        description="Retrieved document chunk.",
    )


class SearchResponse(BaseModel):
    """
    Response returned after semantic search.
    """

    query: str = Field(
        ...,
        description="Original user query.",
    )

    total_results: int = Field(
        ...,
        description="Number of retrieved chunks.",
    )

    results: list[SearchResult]