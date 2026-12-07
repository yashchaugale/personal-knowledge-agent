from fastapi.testclient import TestClient

from backend.app.main import app


client = TestClient(app)


def test_upload_rejects_non_pdf_file():
    response = client.post(
        "/documents/upload",
        files={
            "file": (
                "notes.txt",
                b"This is a text file, not a PDF.",
                "text/plain"
            )
        }
    )

    assert response.status_code == 400
    assert response.json() == {
        "detail": "Only PDF files are supported"
    }


def test_upload_rejects_invalid_pdf():

    response = client.post(
        "/documents/upload",
        files={
            "file": (
                "fake.pdf",
                b"This is not actually a PDF file.",
                "application/pdf"
            )
        }
    )

    assert response.status_code == 400

    assert response.json() == {
        "detail": "Could not read this PDF file"
    }


def test_upload_rejects_file_larger_than_10_mb():

    oversized_content = b"x" * (10 * 1024 * 1024 + 1)

    response = client.post(
        "/documents/upload",
        files={
            "file": (
                "large.pdf",
                oversized_content,
                "application/pdf"
            )
        }
    )

    assert response.status_code == 413

    assert response.json() == {
        "detail": "File size exceeds the 10 MB limit"
    }


def test_upload_reads_only_maximum_allowed_size_plus_one_byte():

    import asyncio
    import pytest

    from fastapi import HTTPException
    from backend.app.api.routes.documents import (
        upload_document,
        MAX_FILE_SIZE
    )

    class TrackingUploadFile:

        filename = "large.pdf"
        read_limit = None

        async def read(self, size=-1):
            self.read_limit = size
            return b"x" * size

    fake_file = TrackingUploadFile()

    with pytest.raises(HTTPException) as exception:
        asyncio.run(upload_document(fake_file))

    assert exception.value.status_code == 413

    assert fake_file.read_limit == MAX_FILE_SIZE + 1
