"""Tests for the ingestion pipeline."""

from unittest.mock import patch

import pytest
from langchain_core.documents import Document

import ingest
from exceptions import IngestionError
from utils import get_default_pdf_path


def test_split_documents_uses_required_size_and_overlap() -> None:
    """Chunks have at most 1000 characters and overlap by 150."""
    text = "".join(chr(0x4E00 + i) for i in range(2500))
    chunks = ingest.split_documents([Document(page_content=text)])
    assert [len(c.page_content) for c in chunks] == [1000, 1000, 800]
    assert chunks[0].page_content[-150:] == chunks[1].page_content[:150]


def test_run_ingestion_stores_chunks_of_the_real_pdf() -> None:
    """The bundled PDF is loaded, split and handed to the vector store."""
    with patch.object(ingest, "store_documents") as store:
        ingest.run_ingestion(get_default_pdf_path())
    chunks = store.call_args.args[0]
    assert any("SuperTechIABrazil" in c.page_content for c in chunks)
    assert store.call_args.kwargs["pre_delete_collection"] is True


def test_run_ingestion_raises_when_pdf_is_missing() -> None:
    """A missing PDF is reported as an IngestionError."""
    with pytest.raises(IngestionError):
        ingest.run_ingestion("/does/not/exist.pdf")
