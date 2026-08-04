from fastapi import APIRouter, HTTPException, Request, UploadFile

from app.services.document_service import DocumentService

router = APIRouter()


@router.post("/documents/upload")
async def upload_document(
    request: Request,
    file: UploadFile,
):

    if file.content_type != "application/pdf":
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed.",
        )

    document_service = DocumentService(
        embedding_service=request.app.state.embedding_service,
        vector_service=request.app.state.vector_service,
    )

    return await document_service.upload_document(file)