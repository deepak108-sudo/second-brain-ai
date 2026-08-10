from pydantic import BaseModel, Field


class VectorSearchResult(BaseModel):
    """
    Internal DTO representing a semantic search result.

    This model isolates the application from the underlying
    vector database SDK.
    """

    score: float = Field(
        ...,
        description="Similarity score returned by the vector database.",
    )

    document_id: str = Field(
        ...,
        description="Unique identifier of the source document.",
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