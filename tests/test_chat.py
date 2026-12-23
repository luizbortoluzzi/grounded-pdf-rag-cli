"""Tests for the chat CLI."""

from unittest.mock import patch

import pytest

import chat


def test_chat_prints_streamed_answer(capsys: pytest.CaptureFixture[str]) -> None:
    """A question is answered and 'sair' ends the loop."""
    with (
        patch("sys.argv", ["chat.py"]),
        patch.object(chat, "search_prompt", return_value=lambda q, stream: iter(["10 ", "mi"])),
        patch("builtins.input", side_effect=["Qual o faturamento?", "sair"]),
    ):
        chat.main()
    assert "RESPOSTA: 10 mi\n" in capsys.readouterr().out


def test_chat_exits_with_error_when_it_cannot_start() -> None:
    """A failed initialization gives a non-zero exit code."""
    with (
        patch("sys.argv", ["chat.py"]),
        patch.object(chat, "search_prompt", return_value=None),
        pytest.raises(SystemExit) as exc_info,
    ):
        chat.main()
    assert exc_info.value.code == 1
