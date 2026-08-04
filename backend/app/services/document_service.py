import uuid

from fastapi import UploadFile

from app.services.chunk_service import ChunkService
from app.services.pdf_service import PDFService
from app.services.text_cleaner import TextCleaner


class DocumentService:

    def __init__(
        self,
        embedding_service,
        vector_service,
    ):
        self.pdf_service = PDFService()
        self.chunk_service = ChunkService()
        self.text_cleaner = TextCleaner()

        self.embedding_service = embedding_service
        self.vector_service = vector_service

    async def upload_document(
        self,
        file: UploadFile,
    ):

        document_id = str(uuid.uuid4())

        result = self.pdf_service.extract_text(file.file)

        cleaned_text = self.text_cleaner.clean(
            result["text"]
        )

        chunks = self.chunk_service.chunk_text(
            cleaned_text
        )

        chunk_texts = [
            chunk["text"]
            for chunk in chunks
        ]

        embeddings = self.embedding_service.generate_embeddings(
            chunk_texts
        )

        self.vector_service.upsert_vectors(
            document_id=document_id,
            filename=file.filename,
            chunks=chunk_texts,
            embeddings=embeddings,
        )

        return {
            "document_id": document_id,
            "filename": file.filename,
            "pages": result["pages"],
            "total_chunks": len(chunks),
            "total_embeddings": len(embeddings),
            "embedding_dimension": len(embeddings[0]),
        }