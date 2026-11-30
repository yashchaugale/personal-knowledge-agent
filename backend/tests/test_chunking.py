import pytest

from backend.app.services.chunking import split_text_into_chunks


def test_text_is_split_into_multiple_chunks():

    text = " ".join(f"word{i}" for i in range(12))

    chunks = split_text_into_chunks(
        text,
        chunk_size=5,
        overlap=2
    )

    assert len(chunks) == 4

    assert chunks[0].split() == [
        "word0", "word1", "word2", "word3", "word4"
    ]


def test_chunks_have_correct_overlap():

    text = " ".join(f"word{i}" for i in range(10))

    chunks = split_text_into_chunks(
        text,
        chunk_size=5,
        overlap=2
    )

    first_chunk = chunks[0].split()
    second_chunk = chunks[1].split()

    assert first_chunk[-2:] == second_chunk[:2]


def test_small_text_produces_one_chunk():

    text = "This is a small document"

    chunks = split_text_into_chunks(
        text,
        chunk_size=500,
        overlap=100
    )

    assert len(chunks) == 1


def test_invalid_chunk_size():

    with pytest.raises(ValueError):
        split_text_into_chunks("Hello world", chunk_size=0)


def test_invalid_overlap():

    with pytest.raises(ValueError):
        split_text_into_chunks(
            "Hello world",
            chunk_size=5,
            overlap=5
        )
        