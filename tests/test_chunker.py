

import pytest

from src.documents.chunker import DocumentChunker


def test_split_text_into_chunks():
    chunker = DocumentChunker(chunk_size=4, overlap=1)

    result = chunker.split_text("one two three four five six seven")

    assert result == [
        "one two three four",
        "four five six seven"
    ]


def test_empty_text_returns_empty_list():
    chunker = DocumentChunker()

    assert chunker.split_text("") == []


def test_short_text_returns_one_chunk():
    chunker = DocumentChunker(chunk_size=5, overlap=1)

    assert chunker.split_text("hello world") == ["hello world"]


def test_invalid_chunk_size():
    with pytest.raises(ValueError):
        DocumentChunker(chunk_size=0)


def test_invalid_overlap():
    with pytest.raises(ValueError):
        DocumentChunker(chunk_size=5, overlap=5)

