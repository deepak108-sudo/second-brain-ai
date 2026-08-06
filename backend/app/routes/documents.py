from fastapi import (
    APIRouter,
    Depends,
    File,
    HTTPException,
    UploadFile,
    status,
)

from app.dependencies.services import get_document_service
from app.schemas.document import UploadDocumentResponse
from app.services.document_service import DocumentService

router = APIRouter(
    prefix="/documents",
    tags=["Documents"],
)


@router.post(
    "/upload",
    response_model=UploadDocumentResponse,
    status_code=status.HTTP_200_OK,
    summary="Upload a PDF document",
    description="Extract text, generate embeddings, and store them in Qdrant.",
)
async def upload_document(
    file: UploadFile = File(...),
    document_service: DocumentService = Depends(
        get_document_service,
    ),
) -> UploadDocumentResponse:
    """
    Upload a PDF document and ingest it into the vector database.
    """

    if file.content_type != "application/pdf":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Only PDF files are allowed.",
        )

    return await document_service.upload_document(file)