from io import BytesIO

from pypdf import PdfReader


def extract_text_from_pdf(file_content: bytes) -> str:
    """
    Extract text from PDF file content.
    """

    pdf_stream = BytesIO(file_content)

    reader = PdfReader(pdf_stream)

    extracted_text = []

    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            extracted_text.append(page_text)

    return "\n".join(extracted_text)