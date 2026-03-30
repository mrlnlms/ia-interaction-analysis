"""Merge de parquets processados por fonte em parquets unificados."""

import logging
from pathlib import Path

import pandas as pd

logger = logging.getLogger(__name__)

TABLE_SUFFIXES = ("conversations", "messages", "events", "project_metadata", "conversation_projects", "guides", "sources")

DEDUP_KEYS = {
    "conversations": "conversation_id",
    "messages": "message_id",
    "events": "event_id",
}


def merge_processed(processed_dir: Path, unified_dir: Path) -> None:
    """Concatena parquets de cada fonte por tipo de tabela.

    Procura arquivos como *_conversations.parquet, *_messages.parquet etc.
    e gera conversations.parquet, messages.parquet etc. no unified_dir.
    word_count ja vem computado pelo BaseParser.save() — nao recomputar aqui.
    """
    unified_dir.mkdir(parents=True, exist_ok=True)

    for suffix in TABLE_SUFFIXES:
        pattern = f"*_{suffix}.parquet"
        files = list(processed_dir.glob(pattern))

        if not files:
            continue

        dfs = [pd.read_parquet(f) for f in files]
        merged = pd.concat(dfs, ignore_index=True)

        # Dedup por chave primaria quando aplicavel
        dedup_key = DEDUP_KEYS.get(suffix)
        if dedup_key and dedup_key in merged.columns:
            before = len(merged)
            merged = merged.drop_duplicates(subset=[dedup_key])
            dupes = before - len(merged)
            if dupes:
                logger.info(f"{suffix}: {dupes} duplicatas removidas")

        merged.to_parquet(unified_dir / f"{suffix}.parquet")
