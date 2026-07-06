# scripts/run_enrichment.py
"""Executa enrichment de episode_id.

Uso:
    python scripts/run_enrichment.py              # offset default (0)
    python scripts/run_enrichment.py --offset 3   # offset customizado
"""

import argparse
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from src.features.episode_id import compute_episodes

UNIFIED_DIR = Path("data/unified")


def main():
    parser = argparse.ArgumentParser(description="Enrichment: episode_id")
    parser.add_argument("--offset", type=int, default=0, help="Offset em horas pro corte do dia (default: 0)")
    args = parser.parse_args()

    print(f"Calculando episodios (offset={args.offset}h)...")
    result = compute_episodes(UNIFIED_DIR, offset_hours=args.offset)

    episodes = result["episodes"]
    ep_msgs = result["episode_messages"]
    messages = result["messages_enriched"]

    # Salvar parquets
    episodes.to_parquet(UNIFIED_DIR / "episodes.parquet", index=False)
    ep_msgs.to_parquet(UNIFIED_DIR / "episode_messages.parquet", index=False)
    messages.to_parquet(UNIFIED_DIR / "messages.parquet", index=False)

    # Resumo
    n_episodes = len(episodes)
    n_pairs = len(ep_msgs)
    n_enriched = messages["episode_id"].notna().sum()

    print(f"\nResultado:")
    print(f"  Episodios: {n_episodes}")
    print(f"  Pares cross-plataforma: {n_pairs}")
    print(f"  messages.parquet atualizado ({n_enriched} msgs com episode_id)")
    print(f"\nArquivos:")
    print(f"  {UNIFIED_DIR / 'episodes.parquet'}")
    print(f"  {UNIFIED_DIR / 'episode_messages.parquet'}")
    print(f"  {UNIFIED_DIR / 'messages.parquet'}")


if __name__ == "__main__":
    main()
