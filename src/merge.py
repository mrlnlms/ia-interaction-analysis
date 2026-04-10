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
    "conversation_projects": ["conversation_id", "project_tag", "tagged_by"],
    "project_metadata": "name",
    "guides": "conversation_id",
    "sources": ["conversation_id", "source_uuid"],
}


def merge_processed(processed_dir: Path, unified_dir: Path) -> None:
    """Merge acumulativo: novos dados de processed sao adicionados ao unified existente.

    Nunca perde dados — se um parquet ja existe em unified_dir, ele e lido e
    concatenado com os novos dados antes de dedup. Isso permite deletar raw/
    apos processamento sem perder dados da base unificada.
    """
    unified_dir.mkdir(parents=True, exist_ok=True)

    for suffix in TABLE_SUFFIXES:
        pattern = f"*_{suffix}.parquet"
        files = list(processed_dir.glob(pattern))

        if not files:
            continue

        dfs = [pd.read_parquet(f) for f in files]

        # Acumular com unified existente
        existing = unified_dir / f"{suffix}.parquet"
        if existing.exists():
            dfs.insert(0, pd.read_parquet(existing))

        merged = pd.concat(dfs, ignore_index=True)

        # Dedup por chave primaria quando aplicavel
        dedup_key = DEDUP_KEYS.get(suffix)
        if dedup_key:
            subset = [dedup_key] if isinstance(dedup_key, str) else dedup_key
            if all(k in merged.columns for k in subset):
                before = len(merged)
                merged = merged.drop_duplicates(subset=subset)
            dupes = before - len(merged)
            if dupes:
                logger.info(f"{suffix}: {dupes} duplicatas removidas")

        merged.to_parquet(unified_dir / f"{suffix}.parquet")
