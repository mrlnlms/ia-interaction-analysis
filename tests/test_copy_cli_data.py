"""Testes para scripts.copy_cli_data — retorno estruturado."""

from pathlib import Path

import pytest


def test_copy_cli_data_returns_structured_dict(tmp_path, monkeypatch):
    """copy_cli_data deve retornar dict {source: {new: [...], updated: [...]}}."""
    fake_home = tmp_path / "home"
    fake_raw = tmp_path / "raw"

    # Claude Code: 1 arquivo root
    cc_src = fake_home / ".claude" / "projects" / "-Users-test-proj"
    cc_src.mkdir(parents=True)
    (cc_src / "abc-123.jsonl").write_text('{"type":"user"}\n')

    # Codex: 1 arquivo
    codex_src = fake_home / ".codex" / "sessions"
    codex_src.mkdir(parents=True)
    (codex_src / "sess1.jsonl").write_text('{"type":"message"}\n')

    # Gemini CLI: vazio
    gemini_src = fake_home / ".gemini" / "tmp"
    gemini_src.mkdir(parents=True)

    monkeypatch.setattr(Path, "home", lambda: fake_home)
    monkeypatch.setattr("scripts.copy_cli_data.RAW", fake_raw)

    from scripts.copy_cli_data import copy_cli_data

    result = copy_cli_data()

    assert "claude_code" in result
    assert "codex" in result
    assert "gemini_cli" in result
    assert "new" in result["claude_code"]
    assert "updated" in result["claude_code"]
    assert len(result["claude_code"]["new"]) == 1
    assert len(result["codex"]["new"]) == 1
    assert len(result["gemini_cli"]["new"]) == 0
    # Os paths retornados devem ser do destino
    assert result["claude_code"]["new"][0].name == "abc-123.jsonl"


def test_copy_cli_data_detects_updated_files(tmp_path, monkeypatch):
    """Se arquivo origem tem mtime > destino, deve aparecer em 'updated'."""
    import os
    import time

    fake_home = tmp_path / "home"
    fake_raw = tmp_path / "raw"

    cc_src = fake_home / ".claude" / "projects" / "-Users-test-proj"
    cc_src.mkdir(parents=True)
    src_file = cc_src / "abc-123.jsonl"
    src_file.write_text('{"type":"user","n":1}\n')

    # Setup destino: copia do source com mtime antigo
    dst_proj = fake_raw / "Claude Code Data" / "-Users-test-proj"
    dst_proj.mkdir(parents=True)
    dst_file = dst_proj / "abc-123.jsonl"
    dst_file.write_text('{"type":"user","n":0}\n')
    old_mtime = time.time() - 100
    os.utime(dst_file, (old_mtime, old_mtime))

    # Garante que source é mais novo
    new_mtime = time.time()
    os.utime(src_file, (new_mtime, new_mtime))

    # Codex e Gemini: vazios
    (fake_home / ".codex" / "sessions").mkdir(parents=True)
    (fake_home / ".gemini" / "tmp").mkdir(parents=True)

    monkeypatch.setattr(Path, "home", lambda: fake_home)
    monkeypatch.setattr("scripts.copy_cli_data.RAW", fake_raw)

    from scripts.copy_cli_data import copy_cli_data

    result = copy_cli_data()

    assert len(result["claude_code"]["new"]) == 0
    assert len(result["claude_code"]["updated"]) == 1


def test_copy_cli_data_handles_subagents(tmp_path, monkeypatch):
    """Arquivos em <project>/<uuid>/subagents/ devem ser copiados e listados."""
    fake_home = tmp_path / "home"
    fake_raw = tmp_path / "raw"

    cc_src = fake_home / ".claude" / "projects" / "-Users-test-proj"
    cc_src.mkdir(parents=True)
    # Root
    (cc_src / "parent-uuid.jsonl").write_text('{}\n')
    # Subagent
    sub_dir = cc_src / "parent-uuid" / "subagents"
    sub_dir.mkdir(parents=True)
    (sub_dir / "sub-uuid.jsonl").write_text('{}\n')

    (fake_home / ".codex" / "sessions").mkdir(parents=True)
    (fake_home / ".gemini" / "tmp").mkdir(parents=True)

    monkeypatch.setattr(Path, "home", lambda: fake_home)
    monkeypatch.setattr("scripts.copy_cli_data.RAW", fake_raw)

    from scripts.copy_cli_data import copy_cli_data

    result = copy_cli_data()

    # 2 arquivos CC (root + subagent)
    assert len(result["claude_code"]["new"]) == 2
    names = {p.name for p in result["claude_code"]["new"]}
    assert names == {"parent-uuid.jsonl", "sub-uuid.jsonl"}
