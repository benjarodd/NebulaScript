"""Smoke tests for the IdeaDeck helpers."""

import tempfile
from pathlib import Path

from auroraprompt.core import IdeaDeck


def test_prompt_emits_intent() -> None:
    deck = IdeaDeck(owner="tester")
    prompt = deck.prompt()
    assert "Idea for" in prompt


def test_record_note_writes_to_journal() -> None:
    with tempfile.TemporaryDirectory() as tmp_dir:
        journal_path = Path(tmp_dir) / "journal.md"
        deck = IdeaDeck(owner="tester", journal_path=journal_path)
        deck.record_note("tested logging", mood="steady")
        data = journal_path.read_text()
    assert "tested logging" in data
    assert "tester (steady)" in data
