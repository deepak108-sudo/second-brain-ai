from pypdf import PdfReader


class PDFService:

    def extract_text(self, file):

        try:

            reader = PdfReader(file)

            page_data = []
            full_text = ""

            for page_number, page in enumerate(reader.pages, start=1):

                extracted_text = page.extract_text()

                if extracted_text:

                    extracted_text = extracted_text.strip()

                    page_data.append(
                        {
                            "page": page_number,
                            "text": extracted_text
                        }
                    )

                    full_text += extracted_text + "\n"

            return {
                "pages": len(reader.pages),
                "text": full_text.strip(),
                "page_data": page_data
            }

        except Exception as e:
            raise Exception(f"Unable to process PDF: {e}")