"""Export NotebookLM via batchexecute API (substitui notebooklm-download.py antigo).

Uso: python scripts/notebooklm-export.py --account hello [--smoke N] [--full]
"""

import argparse
import asyncio

from src.extractors.notebooklm.auth import VALID_ACCOUNTS
from src.extractors.notebooklm.orchestrator import run_export


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--account", required=True, choices=list(VALID_ACCOUNTS))
    parser.add_argument("--full", action="store_true", help="Re-fetch tudo (ignora cutoff)")
    parser.add_argument("--smoke", type=int, default=None, help="Smoke test — limita N notebooks")
    args = parser.parse_args()
    asyncio.run(run_export(args.account, full=args.full, smoke_limit=args.smoke))
