# scripts/validate_episode_window.py
"""Valida janela temporal do episode_id com offsets de 0-6h.

Uso: python scripts/validate_episode_window.py
Output: tabela comparativa no terminal + CSV em data/unified/episode_window_validation.csv
"""

import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from src.features.episode_id import compute_episodes

UNIFIED_DIR = Path("data/unified")
OUTPUT_CSV = UNIFIED_DIR / "episode_window_validation.csv"


def main():
    results = []
    all_seen_pairs = set()

    for offset in range(7):
        result = compute_episodes(UNIFIED_DIR, offset_hours=offset)

        episodes = result["episodes"]
        ep_msgs = result["episode_messages"]

        # Identificar pares unicos (frozenset pra order-independent)
        current_pairs = set()
        for _, row in ep_msgs.iterrows():
            current_pairs.add(frozenset([row["msg_id_a"], row["msg_id_b"]]))

        new_pairs = current_pairs - all_seen_pairs if offset > 0 else set()
        all_seen_pairs |= current_pairs

        results.append({
            "offset_hours": offset,
            "total_episodes": len(episodes),
            "total_pairs": len(ep_msgs),
            "new_pairs": len(new_pairs) if offset > 0 else "-",
            "cumulative_pairs": len(all_seen_pairs),
        })

    df = pd.DataFrame(results)
    print("\n=== Validacao de janela temporal (episode_id) ===\n")
    print(df.to_string(index=False))

    df.to_csv(OUTPUT_CSV, index=False)
    print(f"\nSalvo em {OUTPUT_CSV}")


if __name__ == "__main__":
    main()
