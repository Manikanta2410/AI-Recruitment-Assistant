
from pypdf import PdfReader
from io import BytesIO


def extract_resume_text(uploaded_file):
    """
    Extract text from an uploaded PDF resume.
    """

    try:
        pdf_reader = PdfReader(BytesIO(uploaded_file.getvalue()))

        extracted_text = ""

        for page in pdf_reader.pages:
            text = page.extract_text()

            if text:
                extracted_text += text + "\n"

        return extracted_text.strip()

    except Exception as error:
        return f"Error reading PDF: {error}"
