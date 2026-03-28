import pytest
from pathlib import Path
from src.parsers.notebooklm import NotebookLMParser
import pandas as pd


FIXTURE_7COL = """\
# Inventario NotebookLM

| # | Titulo | Criado | Atualizado | Sources | Fontes | Link |
|---|--------|--------|------------|---------|--------|------|
| 1 | 📘 Geometria do Dialogo | 2026-03-25 | 2026-03-25 | 4 | fonte1, fonte2 | [abrir](https://notebooklm.google.com/notebook/1858be29-9c27-4c14-a4ce-e463990c7044) |
| 2 | 🧩 Defining Visual Analysis | 2025-12-06 | 2026-03-24 | 1 | fonte3 | [abrir](https://notebooklm.google.com/notebook/71d75656-5e55-4d8d-9150-c35681600989) |
"""

FIXTURE_5COL = """\
# Inventario NotebookLM marloonlemes

| # | Titulo | Data | Sources | Link |
|---|--------|------|---------|------|
| 1 | Quantitizar o Quali | 25 de mai. de 2025 | 1 | [abrir](https://notebooklm.google.com/notebook/50772739-c5e7-4dc9-a6a9-ca99a6f24cac) |
| 2 | Transferencia Operacional | 10 de dez. de 2025 | 5 | [abrir](https://notebooklm.google.com/notebook/a84f652b-66f7-42cb-8976-51c8b2a17cf9) |
"""


def _write_fixture(tmp_path, content, filename="inventario.md"):
    p = tmp_path / filename
    p.write_text(content)
    return p


def test_notebooklm_7col(tmp_path):
    path = _write_fixture(tmp_path, FIXTURE_7COL)
    parser = NotebookLMParser(account="pessoal")
    parser.parse(path)

    assert len(parser.conversations) == 2
    assert len(parser.messages) == 0

    conv = parser.conversations[0]
    assert conv.conversation_id == "1858be29-9c27-4c14-a4ce-e463990c7044"
    assert conv.source == "notebooklm"
    assert conv.title == "📘 Geometria do Dialogo"
    assert conv.message_count == 0
    assert conv.account == "pessoal"
    assert conv.created_at == pd.Timestamp("2026-03-25")


def test_notebooklm_5col(tmp_path):
    path = _write_fixture(tmp_path, FIXTURE_5COL)
    parser = NotebookLMParser(account="trabalho")
    parser.parse(path)

    assert len(parser.conversations) == 2

    conv = parser.conversations[0]
    assert conv.conversation_id == "50772739-c5e7-4dc9-a6a9-ca99a6f24cac"
    assert conv.account == "trabalho"
    assert conv.title == "Quantitizar o Quali"
    assert conv.message_count == 0


def test_notebooklm_5col_date_parsing(tmp_path):
    path = _write_fixture(tmp_path, FIXTURE_5COL)
    parser = NotebookLMParser(account="trabalho")
    parser.parse(path)

    conv = parser.conversations[0]
    assert conv.created_at == pd.Timestamp("2025-05-25")


def test_notebooklm_uuid_from_link(tmp_path):
    path = _write_fixture(tmp_path, FIXTURE_7COL)
    parser = NotebookLMParser(account="pessoal")
    parser.parse(path)

    ids = [c.conversation_id for c in parser.conversations]
    assert ids == [
        "1858be29-9c27-4c14-a4ce-e463990c7044",
        "71d75656-5e55-4d8d-9150-c35681600989",
    ]
