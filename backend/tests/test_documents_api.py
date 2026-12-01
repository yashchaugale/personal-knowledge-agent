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
