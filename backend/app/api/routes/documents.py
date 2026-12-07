from fastapi import APIRouter, UploadFile, File, HTTPException

from backend.app.services.document_processor import extract_pages_from_pdf
from backend.app.services.chunking import split_pages_into_chunks


router = APIRouter()

MAX_FILE_SIZE = 10 * 1024 * 1024  # 10 MB


@router.post("/documents/upload")
async def upload_document(file: UploadFile = File(...)):

    filename = file.filename or ""

    if not filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are supported"
        )

    content = await file.read(MAX_FILE_SIZE + 1)

    if len(content) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=413,
            detail="File size exceeds the 10 MB limit"
        )

    try:
        pages = extract_pages_from_pdf(content)

        extracted_text = "\n".join(
            page["text"] for page in pages
        )

        chunks = split_pages_into_chunks(
            pages,
            chunk_size=500,
            overlap=100
        )

    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Could not read this PDF file"
        )

    return {
        "filename": filename,
        "file_size": len(content),
        "character_count": len(extracted_text),
        "total_pages": len(pages),
        "total_chunks": len(chunks),
        "chunks": chunks,
        "message": "PDF uploaded, extracted and chunked successfully"
    }
