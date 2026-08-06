import logging
import uuid

from fastapi import UploadFile

from app.schemas.document import UploadDocumentResponse
from app.services.chunk_service import ChunkService
from app.services.embedding_service import EmbeddingService
from app.services.pdf_service import PDFService
from app.services.text_cleaner import TextCleaner
from app.services.vector_service import VectorService

logger = logging.getLogger(__name__)


class DocumentService:
    """
    Handles the complete document ingestion pipeline.

    Pipeline:
        PDF
            ↓
        Text Extraction
            ↓
        Text Cleaning
            ↓
        Chunking
            ↓
        Embedding Generation
            ↓
        Vector Storage (Qdrant)
    """

    def __init__(
        self,
        embedding_service: EmbeddingService,
        vector_service: VectorService,
    ) -> None:
        self.pdf_service = PDFService()
        self.text_cleaner = TextCleaner()
        self.chunk_service = ChunkService()

        self.embedding_service = embedding_service
        self.vector_service = vector_service

    async def upload_document(
        self,
        file: UploadFile,
    ) -> UploadDocumentResponse:
        """
        Process an uploaded PDF and store its embeddings in Qdrant.
        """

        logger.info(
            "Started processing document '%s'.",
            file.filename,
        )

        document_id = str(uuid.uuid4())

        extracted_document = self.pdf_service.extract_text(
            file.file
        )

        logger.info(
            "Extracted text from %d pages.",
            extracted_document.pages,
        )

        cleaned_text = self.text_cleaner.clean(
            extracted_document.text
        )

        chunks = self.chunk_service.chunk_text(
            cleaned_text
        )

        logger.info(
            "Generated %d chunks.",
            len(chunks),
        )

        chunk_texts = [
            chunk["text"]
            for chunk in chunks
        ]

        embeddings = (
            self.embedding_service.generate_embeddings(
                chunk_texts
            )
        )

        self.vector_service.upsert_vectors(
            document_id=document_id,
            filename=file.filename,
            chunks=chunk_texts,
            embeddings=embeddings,
        )

        logger.info(
            "Stored document '%s' in Qdrant.",
            file.filename,
        )

        embedding_dimension = (
            len(embeddings[0])
            if embeddings
            else 0
        )

        logger.info(
            "Completed processing document '%s'.",
            file.filename,
        )

        return UploadDocumentResponse(
            document_id=document_id,
            filename=file.filename,
            pages=extracted_document.pages,
            total_chunks=len(chunks),
            total_embeddings=len(embeddings),
            embedding_dimension=embedding_dimension,
        )