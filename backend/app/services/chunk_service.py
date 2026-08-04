from typing import List, Dict


class ChunkService:

    def chunk_text(
        self,
        text: str,
        chunk_size: int = 500,
        overlap: int = 100,
    ) -> List[Dict]:

        if not text:
            return []

        if chunk_size <= overlap:
            raise ValueError("chunk_size must be greater than overlap.")

        text = " ".join(text.split())

        chunks = []
        start = 0
        chunk_id = 1
        text_length = len(text)

        while start < text_length:

            end = min(start + chunk_size, text_length)

            # Try not to break words
            if end < text_length:
                last_space = text.rfind(" ", start, end)

                if last_space != -1 and last_space > start:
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

            # Finished processing the document
            if end >= text_length:
                break

            # Calculate next start position
            start = max(end - overlap, start + 1)

        return chunks