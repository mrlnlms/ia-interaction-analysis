"""Testes de scripts.ingest_cli — orquestracao e helpers."""

from pathlib import Path
import pandas as pd


def test_parse_incremental_empty_when_no_files():
    """parse_incremental retorna DataFrames vazios quando nao ha arquivos pra processar."""
    from scripts.ingest_cli import parse_incremental

    empty_copy = {
        "claude_code": {"new": [], "updated": []},
        "codex":       {"new": [], "updated": []},
        "gemini_cli":  {"new": [], "updated": []},
    }
    result = parse_incremental(empty_copy)

    assert result["conversations"].empty
    assert result["messages"].empty
    assert result["events"].empty


def test_regenerate_pending_csv_handles_missing_enriched(tmp_path, monkeypatch):
    """Se enriched_projects.parquet nao existe, retorna 0 sem erro."""
    monkeypatch.setattr("scripts.ingest_cli.CURATED", tmp_path)
    monkeypatch.setattr("scripts.ingest_cli.UNIFIED", tmp_path)

    from scripts.ingest_cli import regenerate_pending_csv
    count = regenerate_pending_csv()
    assert count == 0


def test_print_summary_formats_deltas(capsys):
    """print_summary imprime cabecalho, deltas por fonte e fila pendente."""
    from scripts.ingest_cli import print_summary

    copy_result = {
        "claude_code": {"new": [Path("a")], "updated": [Path("b"), Path("c")]},
        "codex":       {"new": [],          "updated": []},
        "gemini_cli":  {"new": [Path("d")], "updated": []},
    }
    print_summary(copy_result, pending_count=42)

    out = capsys.readouterr().out
    assert "Ingestao CLI" in out
    assert "+1 novos, 2 retomados" in out  # claude_code
    assert "Codex" in out and "sem mudancas" in out
    assert "+1 novos" in out  # gemini_cli (sem "retomados")
    assert "42 conversas sem project_group" in out
