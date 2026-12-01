from io import BytesIO

from pypdf import PdfReader


def extract_pages_from_pdf(file_content: bytes) -> list[dict]:

    pdf_stream = BytesIO(file_content)

    reader = PdfReader(pdf_stream)

    extracted_pages = []

    for page_number, page in enumerate(reader.pages, start=1):

        page_text = page.extract_text() or ""

        if page_text.strip():

            extracted_pages.append({
                "page_number": page_number,
                "text": page_text
            })

    return extracted_pages


def extract_text_from_pdf(file_content: bytes) -> str:

    pages = extract_pages_from_pdf(file_content)

    return "\n".join(
        page["text"] for page in pages
    )