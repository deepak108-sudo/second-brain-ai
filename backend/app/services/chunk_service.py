import logging
from typing import Any

logger = logging.getLogger(__name__)


class ChunkService:
    """
    Splits cleaned text into overlapping chunks while preserving words.
    """

    def chunk_text(
        self,
        text: str,
        chunk_size: int = 500,
        overlap: int = 100,
    ) -> list[dict[str, Any]]:
        """
        Split text into overlapping chunks.

        Args:
            text: Cleaned input text.
            chunk_size: Maximum number of characters per chunk.
            overlap: Number of overlapping characters between chunks.

        Returns:
            A list of chunk dictionaries containing metadata.
        """

        logger.info(
            "Starting text chunking (chunk_size=%d, overlap=%d).",
            chunk_size,
            overlap,
        )

        if not text:
            logger.warning("Received empty text for chunking.")
            return []

        if chunk_size <= overlap:
            logger.error(
                "Invalid chunk configuration (chunk_size=%d, overlap=%d).",
                chunk_size,
                overlap,
            )
            raise ValueError(
                "chunk_size must be greater than overlap."
            )

        text = " ".join(text.split())

        chunks: list[dict[str, Any]] = []

        start = 0
        chunk_id = 1
        text_length = len(text)

        while start < text_length:

            end = min(start + chunk_size, text_length)

            if end < text_length:
                last_space = text.rfind(" ", start, end)

                if last_space > start:
                    end = last_space

            chunk = text[start:end].strip()

            if chunk:
                chunks.append(
                    {
                        "chunk_id": chunk_id,
                        "start_char": start,
                        "end_char": end,
                        "text": chunk,
                    }
                )

                chunk_id += 1

            if end >= text_length:
                break

            start = max(end - overlap, start + 1)

        logger.info(
            "Chunking completed successfully. Generated %d chunks.",
            len(chunks),
        )

        return chunks