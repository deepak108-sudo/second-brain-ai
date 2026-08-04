import re


class TextCleaner:

    def clean(self, text: str) -> str:
        """
        Clean extracted PDF text.
        """

        # Remove extra spaces
        text = re.sub(r"[ \t]+", " ", text)

        # Remove more than 2 blank lines
        text = re.sub(r"\n{3,}", "\n\n", text)

        # Remove leading/trailing spaces
        text = text.strip()

        return text