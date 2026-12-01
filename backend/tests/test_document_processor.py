from io import BytesIO

from pypdf import PdfWriter

from types import SimpleNamespace

from backend.app.services.document_processor import (
    extract_pages_from_pdf,
    extract_text_from_pdf
)


def create_sample_pdf():

    writer = PdfWriter()

    writer.add_blank_page(width=300, height=300)

    pdf_stream = BytesIO()

    writer.write(pdf_stream)

    return pdf_stream.getvalue()

def test_blank_pdf_returns_no_extracted_pages():

    pdf_content = create_sample_pdf()

    pages = extract_pages_from_pdf(pdf_content)

    assert pages == []

def test_pdf_extraction_preserves_page_numbers(monkeypatch):

    fake_pages = [
        SimpleNamespace(extract_text=lambda: "Introduction to AI"),
        SimpleNamespace(extract_text=lambda: "Understanding RAG"),
        SimpleNamespace(extract_text=lambda: "Building AI agents")
    ]

    fake_reader = SimpleNamespace(pages=fake_pages)

    monkeypatch.setattr(
        "backend.app.services.document_processor.PdfReader",
        lambda stream: fake_reader
    )

    pages = extract_pages_from_pdf(b"fake pdf content")

    assert len(pages) == 3

    assert pages[0]["page_number"] == 1
    assert pages[1]["page_number"] == 2
    assert pages[2]["page_number"] == 3

    assert pages[1]["text"] == "Understanding RAG"


def test_extract_text_from_pdf_combines_page_text(monkeypatch):

    fake_pages = [
        SimpleNamespace(extract_text=lambda: "Introduction to AI"),
        SimpleNamespace(extract_text=lambda: "Understanding RAG"),
        SimpleNamespace(extract_text=lambda: "Building AI agents")
    ]

    fake_reader = SimpleNamespace(pages=fake_pages)

    monkeypatch.setattr(
        "backend.app.services.document_processor.PdfReader",
        lambda stream: fake_reader
    )

    extracted_text = extract_text_from_pdf(b"fake pdf content")

    assert extracted_text == (
        "Introduction to AI\n"
        "Understanding RAG\n"
        "Building AI agents"
    )