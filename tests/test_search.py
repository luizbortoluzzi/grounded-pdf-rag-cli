"""Tests for search and answer generation."""

from unittest.mock import MagicMock, patch

import pytest
from langchain_core.documents import Document

import search


@pytest.mark.parametrize("stream", [False, True])
def test_answer_uses_top_10_chunks_as_context(stream: bool) -> None:
    """The question retrieves k=10 chunks, which reach the LLM prompt."""
    store, llm = MagicMock(), MagicMock()
    store.similarity_search_with_score.return_value = [
        (Document(page_content="chunk A"), 0.1),
        (Document(page_content="chunk B"), 0.2),
    ]
    llm.invoke.return_value = MagicMock(content="resposta")
    llm.stream.return_value = [MagicMock(content="res"), MagicMock(content="posta")]

    with (
        patch.object(search, "get_vector_store", return_value=store),
        patch.object(search, "get_chat_model", return_value=llm),
    ):
        answer = "".join(search._answer_question("Qual?", stream=stream))

    assert answer == "resposta"
    store.similarity_search_with_score.assert_called_once_with("Qual?", k=10)
    prompt = (llm.stream if stream else llm.invoke).call_args.args[0]
    assert "chunk A\n\nchunk B" in prompt
    assert "Qual?" in prompt


def test_search_prompt_returns_none_when_store_is_unavailable() -> None:
    """Initialization failures are reported as None."""
    with (
        patch.object(search.config, "OPENAI_API_KEY", "sk-test"),
        patch.object(search, "get_vector_store", side_effect=RuntimeError("down")),
    ):
        assert search.search_prompt() is None
