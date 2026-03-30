"""Merge de parquets processados por fonte em parquets unificados."""

from pathlib import Path

import pandas as pd


TABLE_SUFFIXES = ("conversations", "messages", "events", "project_metadata", "conversation_projects", "guides", "sources")


def merge_processed(processed_dir: Path, unified_dir: Path) -> None:
    """Concatena parquets de cada fonte por tipo de tabela.

    Procura arquivos como *_conversations.parquet, *_messages.parquet etc.
    e gera conversations.parquet, messages.parquet etc. no unified_dir.
    """
    unified_dir.mkdir(parents=True, exist_ok=True)

    for suffix in TABLE_SUFFIXES:
        pattern = f"*_{suffix}.parquet"
        files = list(processed_dir.glob(pattern))

        if not files:
            continue

        dfs = [pd.read_parquet(f) for f in files]
        merged = pd.concat(dfs, ignore_index=True)

        # Enriquecer messages com word_count
        if suffix == "messages" and "content" in merged.columns:
            merged["word_count"] = merged["content"].fillna("").str.split().str.len()

        merged.to_parquet(unified_dir / f"{suffix}.parquet")
