from fastapi import APIRouter, UploadFile, File, HTTPException

from backend.app.services.document_processor import extract_text_from_pdf

from backend.app.services.chunking import split_text_into_chunks

router = APIRouter()


@router.post("/documents/upload")
async def upload_document(file: UploadFile = File(...)):

    filename = file.filename or ""

    if not filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are supported"
        )

    content = await file.read()

    try:
        extracted_text = extract_text_from_pdf(content)

        chunks = split_text_into_chunks(
            extracted_text,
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
        "total_chunks": len(chunks),
        "chunks": chunks,
        "message": "PDF uploaded, extracted and chunked successfully"
    }