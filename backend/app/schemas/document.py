from pydantic import BaseModel


class PageData(BaseModel):
    page: int
    text: str


class ExtractedDocument(BaseModel):
    pages: int
    text: str
    page_data: list[PageData]


class UploadDocumentResponse(BaseModel):
    document_id: str
    filename: str
    pages: int
    total_chunks: int
    total_embeddings: int
    embedding_dimension: int