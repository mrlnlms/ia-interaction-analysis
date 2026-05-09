#!/usr/bin/env python3
"""Smoke test do unified pos-dvc-update.

Valida o contrato em docs/unified-schema.md:
  1. 4 tabelas presentes (conversations, messages, conversation_projects, events)
  2. Colunas esperadas + dtypes batem
  3. PKs sem nulls (NOT NULL hard)
  4. VALID_SOURCES bate com 12 fontes esperadas
  5. Linhas nao encolheram vs baseline anterior

Uso: python scripts/smoke_test_unified.py
Baseline: scripts/.smoke_baseline.json (gitignored, criado/atualizado em runs OK).
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from src.db import DuckDBManager  # noqa: E402

BASELINE_PATH = Path(__file__).parent / ".smoke_baseline.json"

EXPECTED_SOURCES = {
    "chatgpt", "claude_ai", "claude_code", "codex", "deepseek",
    "gemini", "gemini_cli", "grok", "kimi", "notebooklm", "perplexity", "qwen",
}

# Schema esperado: {table: {column: dtype}}. Verificado contra DESCRIBE.
SCHEMA: dict[str, dict[str, str]] = {
    "conversations": {
        "conversation_id": "VARCHAR",
        "source": "VARCHAR",
        "title": "VARCHAR",
        "created_at": "TIMESTAMP",
        "updated_at": "TIMESTAMP",
        "message_count": "BIGINT",
        "model": "VARCHAR",
        "account": "VARCHAR",
        "mode": "VARCHAR",
        "project": "VARCHAR",
        "url": "VARCHAR",
        "interaction_type": "VARCHAR",
        "parent_session_id": "VARCHAR",
    },
    "messages": {
        "message_id": "VARCHAR",
        "conversation_id": "VARCHAR",
        "source": "VARCHAR",
        "sequence": "BIGINT",
        "role": "VARCHAR",
        "content": "VARCHAR",
        "model": "VARCHAR",
        "created_at": "TIMESTAMP",
        "account": "VARCHAR",
        "token_count": "DOUBLE",
        "word_count": "BIGINT",
        "attachment_names": "VARCHAR",
        "content_types": "VARCHAR",
        "thinking": "VARCHAR",
    },
    "conversation_projects": {
        "conversation_id": "VARCHAR",
        "project_tag": "VARCHAR",
        "tagged_by": "VARCHAR",
        "confidence": "INTEGER",
    },
    "events": {
        "event_id": "VARCHAR",
        "conversation_id": "VARCHAR",
        "source": "VARCHAR",
        "event_type": "VARCHAR",
        "tool_name": "VARCHAR",
    },
}

# Campos hard NOT NULL (PKs e chaves de filtro transversal).
NOT_NULL: dict[str, list[str]] = {
    "conversations": ["conversation_id", "source"],
    "messages": ["message_id", "conversation_id", "source", "role"],
    "conversation_projects": ["conversation_id", "project_tag"],
    "events": ["event_id", "conversation_id", "source"],
}

TABLES = list(SCHEMA.keys())


def main() -> int:
    db = DuckDBManager(ROOT / "data" / "unified")
    failures: list[str] = []
    warnings: list[str] = []

    # 1. Schema (colunas esperadas presentes + dtypes batem). Colunas extras OK.
    for table, expected in SCHEMA.items():
        actual = (
            db.query(f"DESCRIBE {table}")
            .set_index("column_name")["column_type"]
            .to_dict()
        )
        for col, dtype in expected.items():
            if col not in actual:
                failures.append(f"{table}: coluna `{col}` ausente")
            elif actual[col] != dtype:
                failures.append(
                    f"{table}.{col}: tipo esperado {dtype}, atual {actual[col]}"
                )

    # 2. NOT NULL
    for table, cols in NOT_NULL.items():
        for col in cols:
            n = int(db.query(
                f"SELECT COUNT(*) FROM {table} WHERE {col} IS NULL"
            ).iloc[0, 0])
            if n > 0:
                failures.append(f"{table}.{col}: {n:,} nulls (esperado 0)")

    # 3. VALID_SOURCES
    actual_sources = set(
        db.query("SELECT DISTINCT source FROM conversations")["source"]
    )
    missing = EXPECTED_SOURCES - actual_sources
    extra = actual_sources - EXPECTED_SOURCES
    if missing:
        failures.append(f"sources faltando: {sorted(missing)}")
    if extra:
        failures.append(f"sources extras (nao esperados): {sorted(extra)}")

    # 4. Linhas nao encolheram vs baseline
    counts = {
        t: int(db.query(f"SELECT COUNT(*) FROM {t}").iloc[0, 0]) for t in TABLES
    }
    baseline_existed = BASELINE_PATH.exists()
    if baseline_existed:
        baseline = json.loads(BASELINE_PATH.read_text())
        for t, n in counts.items():
            old = baseline.get(t, 0)
            if n < old:
                failures.append(f"{t}: encolheu de {old:,} pra {n:,}")
            elif n == old:
                warnings.append(f"{t}: identico ao baseline ({n:,})")
            else:
                warnings.append(f"{t}: cresceu {old:,} -> {n:,} (+{n - old:,})")

    db.close()

    if failures:
        print("SMOKE TEST FALHOU:")
        for f in failures:
            print(f"  [FAIL] {f}")
        return 1

    if not baseline_existed:
        print("[INFO] Baseline nao existia — criando.")

    BASELINE_PATH.write_text(json.dumps(counts, indent=2))

    print(f"SMOKE TEST OK ({sum(counts.values()):,} rows total)")
    for t, n in counts.items():
        print(f"  {t}: {n:,}")
    if warnings:
        print()
        for w in warnings:
            print(f"  [info] {w}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
