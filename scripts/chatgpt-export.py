"""Captura ChatGPT em Python.

Uso:
    python scripts/chatgpt-export.py [--output-dir PATH] [--no-voice-pass] [--dry-run]
                                     [--since last|ISO_DATETIME]

Modos:
    (sem --since)       Brute force: fetcha todas as convs (default, ~30min pra ~1200 convs)
    --since last        Incremental: cutoff = run_started_at da última captura. So fetcha
                        convs novas ou com update_time > cutoff. (~3min, dominado pela discovery)
    --since ISO         Incremental com cutoff manual (ex: --since 2026-04-23T00:00:00)

Requer login previo via:
    python scripts/chatgpt-login.py
"""

import argparse
import asyncio
import logging
from datetime import datetime
from pathlib import Path

from src.extractors.chatgpt.models import CaptureOptions
from src.extractors.chatgpt.orchestrator import run_capture


def _default_output_dir() -> Path:
    today = datetime.now().strftime("%Y-%m-%d")
    return Path(f"data/raw/ChatGPT Data {today}")


def main():
    parser = argparse.ArgumentParser(description="Captura convs do ChatGPT via Python")
    parser.add_argument("--output-dir", type=Path, default=None)
    parser.add_argument("--no-voice-pass", action="store_true", help="Pula DOM voice pass")
    parser.add_argument("--dry-run", action="store_true", help="So descoberta, nao baixa")
    parser.add_argument(
        "--since",
        type=str,
        default=None,
        help="Modo incremental: 'last' (cutoff = ultima captura) ou ISO datetime "
             "(ex: 2026-04-23T00:00:00). So fetcha convs novas ou com update_time > cutoff.",
    )
    parser.add_argument("-v", "--verbose", action="store_true")
    args = parser.parse_args()

    level = logging.DEBUG if args.verbose else logging.INFO
    logging.basicConfig(level=level, format="%(asctime)s %(levelname)s %(message)s")

    output_dir = args.output_dir or _default_output_dir()
    options = CaptureOptions(
        skip_voice=args.no_voice_pass,
        dry_run=args.dry_run,
        since=args.since,
    )

    report = asyncio.run(run_capture(output_dir, options))
    print("\n" + report.summary())


if __name__ == "__main__":
    main()
