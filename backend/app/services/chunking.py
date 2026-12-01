def split_text_into_chunks(
    text: str,
    chunk_size: int = 500,
    overlap: int = 100
) -> list[str]:

    if chunk_size <= 0:
        raise ValueError("Chunk size must be greater than zero")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("Overlap must be between zero and chunk size")

    words = text.split()

    chunks = []

    start = 0

    while start < len(words):

        end = start + chunk_size

        chunk_words = words[start:end]

        chunk = " ".join(chunk_words)

        chunks.append(chunk)

        start += chunk_size - overlap

    return chunks


def split_pages_into_chunks(
    pages: list[dict],
    chunk_size: int = 500,
    overlap: int = 100
) -> list[dict]:

    chunks = []

    for page in pages:

        page_number = page["page_number"]
        page_text = page["text"]

        page_chunks = split_text_into_chunks(
            page_text,
            chunk_size=chunk_size,
            overlap=overlap
        )

        for chunk in page_chunks:

            chunks.append({
                "chunk_index": len(chunks),
                "page_number": page_number,
                "content": chunk
            })

    return chunks