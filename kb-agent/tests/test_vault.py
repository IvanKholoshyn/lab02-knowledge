"""Читання сховища, розбиття на фрагменти, валідатор."""

import pytest

from agent.errors import DecisionError
from agent.validator import validate_decision
from kb.chunker import chunk_note
from kb.vault import iter_notes, parse_note, resolve_note_path


def test_properties_tags_and_links(vault):
    note = parse_note(vault, vault / "Якість" / "Code review.md")
    assert note.title == "Code review"
    assert {"якість", "рев"} <= set(note.tags)
    assert "Definition of Done" in note.links


def test_service_folders_are_skipped(vault):
    (vault / "_templates").mkdir()
    (vault / "_templates" / "T.md").write_text("# T", encoding="utf-8")
    assert len(list(iter_notes(vault))) == 10


def test_path_outside_vault_is_rejected(vault):
    with pytest.raises(ValueError):
        resolve_note_path(vault, "../../etc/passwd")
    with pytest.raises(ValueError):
        resolve_note_path(vault, "/etc/passwd")


def test_chunks_follow_headings(vault):
    chunks = chunk_note(parse_note(vault, vault / "Архітектура" / "ADR.md"))
    assert [c.heading for c in chunks] == ["ADR > Структура ADR", "ADR > Коли писати"]
    assert "Нотатка: ADR" in chunks[0].embed_text
    assert "[[" not in chunks[1].embed_text


def test_validator_rejects_unknown_action_and_argument():
    with pytest.raises(DecisionError):
        validate_decision({"action": "write_note", "arguments": {}})
    with pytest.raises(DecisionError):
        validate_decision({"action": "read_note", "arguments": {"path": "a", "x": "b"}})
