import logging
from typing import BinaryIO

from pypdf import PdfReader

from app.schemas.document import (
    ExtractedDocument,
    PageData,
)

logger = logging.getLogger(__name__)


class PDFService:
    """
    Service responsible for extracting text from PDF documents.
    """

    def extract_text(
        self,
        file: BinaryIO,
    ) -> ExtractedDocument:
        """
        Extract text and page-wise content from a PDF file.
        """

        logger.info("Starting PDF extraction.")

        try:
            reader = PdfReader(file)

            page_data: list[PageData] = []
            full_text_parts: list[str] = []

            for page_number, page in enumerate(
                reader.pages,
                start=1,
            ):
                extracted_text = page.extract_text()

                if not extracted_text:
                    continue

                extracted_text = extracted_text.strip()

                page_data.append(
                    PageData(
                        page=page_number,
                        text=extracted_text,
                    )
                )

                full_text_parts.append(extracted_text)

            logger.info(
                "Successfully extracted text from %d pages.",
                len(reader.pages),
            )

            return ExtractedDocument(
                pages=len(reader.pages),
                text="\n".join(full_text_parts),
                page_data=page_data,
            )

        except Exception as exc:
            logger.exception("Failed to extract text from PDF.")
            raise RuntimeError(
                "Unable to process PDF."
            ) from exc