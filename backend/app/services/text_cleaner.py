import logging
import re

logger = logging.getLogger(__name__)


class TextCleaner:
    """
    Cleans raw text extracted from PDF documents.
    """

    def clean(
        self,
        text: str,
    ) -> str:
        """
        Normalize whitespace in extracted text.
        """

        if not text:
            logger.warning(
                "Received empty text for cleaning."
            )
            return ""

        logger.info("Cleaning extracted text.")

        # Replace multiple spaces and tabs with a single space.
        text = re.sub(
            r"[ \t]+",
            " ",
            text,
        )

        # Replace three or more blank lines with two.
        text = re.sub(
            r"\n{3,}",
            "\n\n",
            text,
        )

        cleaned_text = text.strip()

        logger.info("Text cleaning completed.")

        return cleaned_text