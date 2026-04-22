"""Ingestao incremental de exports Claude.ai (web).

Aplica o mesmo padrao guardrail dos CLI: parse so do export passado + upsert_unified
por conversation_id. Nao reprocessa exports anteriores, nao toca data/raw/.

Uso:
  python scripts/ingest_web_claude.py "/path/para/Claude Data Batch 0000"
  python scripts/ingest_web_claude.py "data/raw/Claude Data Apr 18 2026"

Guardrails:
- Escrita atomica no unified (upsert_unified): falha no meio nao corrompe estado anterior
- So mexe em conversations.parquet + messages.parquet — nao toca projects/memories/events
- Convs existentes (ja no unified) tem updated_at substituido pela versao do novo export;
  convs nao presentes no novo export permanecem inalteradas
- Nao move/copia o raw. Mover pra data/raw/ e passo manual separado.
"""

import argparse
import json
import logging
import sys
from datetime import datetime
from pathlib import Path

import pandas as pd

from src.merge import upsert_unified
from src.parsers.claude_ai import ClaudeAIParser

logging.basicConfig(level=logging.INFO, format="%(message)s")
logger = logging.getLogger(__name__)

PROJECT_ROOT = Path(__file__).resolve().parent.parent
UNIFIED = PROJECT_ROOT / "data/unified"


def load_export_uuids(conversations_json: Path) -> set[str]:
    with open(conversations_json, encoding="utf-8") as f:
        return {c["uuid"] for c in json.load(f)}


def classify_export(unified_dir: Path, export_uuids: set[str]) -> tuple[set[str], set[str]]:
    """Separa UUIDs do export em (novos, ja_existentes) comparando com o unified atual."""
    conv_parquet = unified_dir / "conversations.parquet"
    if not conv_parquet.exists():
        return export_uuids, set()

    existing = pd.read_parquet(conv_parquet, columns=["conversation_id", "source"])
    existing_claude = set(existing[existing["source"] == "claude_ai"]["conversation_id"])

    new = export_uuids - existing_claude
    updated = export_uuids & existing_claude
    return new, updated


def ingest_export(export_dir: Path) -> dict:
    """Parse + upsert. Retorna dict com resumo."""
    conv_file = export_dir / "conversations.json"
    if not conv_file.exists():
        raise FileNotFoundError(f"conversations.json nao encontrado em {export_dir}")

    export_uuids = load_export_uuids(conv_file)
    new_uuids, updated_uuids = classify_export(UNIFIED, export_uuids)

    logger.info(f"Export: {export_dir.name}")
    logger.info(f"  Total no export: {len(export_uuids)} conversas")
    logger.info(f"  Novas: {len(new_uuids)}")
    logger.info(f"  Ja existentes (updated_at sera reescrito): {len(updated_uuids)}")

    parser = ClaudeAIParser()
    parser.parse_files([conv_file])

    conv_df = parser.conversations_df()
    msg_df = parser.messages_df()

    logger.info(f"  Parseadas: {len(conv_df)} convs, {len(msg_df)} mensagens")

    upsert_unified(UNIFIED, {
        "conversations": conv_df,
        "messages": msg_df,
    })

    logger.info(f"  Upsert concluido em {UNIFIED}")

    return {
        "export_dir": str(export_dir),
        "total_in_export": len(export_uuids),
        "new": len(new_uuids),
        "updated": len(updated_uuids),
        "convs_parsed": len(conv_df),
        "msgs_parsed": len(msg_df),
    }


def print_post_upsert_counts() -> None:
    """Le o unified depois do upsert pra confirmar o total de claude_ai."""
    conv_parquet = UNIFIED / "conversations.parquet"
    df = pd.read_parquet(conv_parquet, columns=["conversation_id", "source"])
    claude_total = (df["source"] == "claude_ai").sum()
    logger.info(f"  Total claude_ai no unified apos upsert: {claude_total}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("export_dir", help="Pasta do export Claude.ai (contem conversations.json)")
    args = ap.parse_args()

    export_dir = Path(args.export_dir).expanduser()
    if not export_dir.is_dir():
        logger.error(f"Pasta nao existe: {export_dir}")
        sys.exit(1)

    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    print()
    print("=" * 60)
    print(f"  Ingestao Claude.ai web — {now}")
    print("=" * 60)

    summary = ingest_export(export_dir)
    print_post_upsert_counts()

    print("=" * 60)
    print()
    return summary


if __name__ == "__main__":
    main()

    # Backup DVC + push pro Google Drive (docs/dvc-runbook.md)
    import subprocess
    subprocess.run(["bash", str(Path(__file__).parent / "backup_to_dvc.sh")], check=False)
