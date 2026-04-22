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

        # Dedup por chave primaria quando aplicavel.
        # keep='last': dados NOVOS (processed) ganham sobre unified existente.
        # Ordem do concat e: [unified_antigo, processed_novos...] — ultimo vence.
        # Isso garante que fix de parser propague sem precisar apagar unified/.
        dedup_key = DEDUP_KEYS.get(suffix)
        if dedup_key:
            subset = [dedup_key] if isinstance(dedup_key, str) else dedup_key
            if all(k in merged.columns for k in subset):
                before = len(merged)
                merged = merged.drop_duplicates(subset=subset, keep="last")
                dupes = before - len(merged)
                if dupes:
                    logger.info(f"{suffix}: {dupes} duplicatas removidas")

        merged.to_parquet(unified_dir / f"{suffix}.parquet")


def upsert_unified(unified_dir: Path, new_dfs: dict[str, pd.DataFrame | None]) -> None:
    """Append/replace em tabelas do unified com escrita atomica.

    Para cada (tabela, DataFrame) em new_dfs:
      1. Le o parquet existente em unified_dir/<tabela>.parquet (se houver)
      2. Remove linhas do existente cujo conversation_id esta em new_df
      3. Concatena existente (filtrado) + new_df
      4. Escreve em <tabela>.parquet.tmp e renomeia (atomic)

    Tabelas tipicas: conversations, messages, events. Chave usada: conversation_id
    (todas as tabelas CLI tem essa coluna — ver CLAUDE.md#schema).

    DataFrames vazios ou None sao ignorados.
    Parquet antigo permanece integro em caso de falha na escrita.
    """
    unified_dir.mkdir(parents=True, exist_ok=True)

    for table, new_df in new_dfs.items():
        if new_df is None or new_df.empty:
            continue

        target = unified_dir / f"{table}.parquet"
        tmp = unified_dir / f"{table}.parquet.tmp"

        if target.exists():
            existing = pd.read_parquet(target)
            if "conversation_id" in existing.columns and "conversation_id" in new_df.columns:
                ids_to_replace = set(new_df["conversation_id"].unique())
                existing = existing[~existing["conversation_id"].isin(ids_to_replace)]
            merged = pd.concat([existing, new_df], ignore_index=True)
        else:
            merged = new_df

        merged.to_parquet(tmp)
        tmp.rename(target)
