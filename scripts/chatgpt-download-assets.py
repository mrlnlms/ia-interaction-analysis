"""Download de imagens + project files do ChatGPT via Playwright intercept.

Uso:
    python scripts/chatgpt-download-assets.py [raw_dir]
                                              [--only-conv ID] [--include-projects]

Exemplos:
    # Todas as convs com imagens do raw mais recente
    python scripts/chatgpt-download-assets.py "data/raw/ChatGPT Data 2026-04-23T12-40"

    # So 1 conv (pra teste)
    python scripts/chatgpt-download-assets.py "data/raw/ChatGPT Data ..." \\
        --only-conv 69e77b68-23b8-83e9-bca7-924256fc8e67
"""

import argparse
import asyncio
import logging
from pathlib import Path

from src.extractors.chatgpt.asset_downloader import run_asset_download


def main():
    parser = argparse.ArgumentParser(description="Download assets do ChatGPT")
    parser.add_argument("raw_dir", type=Path, help="Dir do raw com chatgpt_raw.json")
    parser.add_argument(
        "--only-conv",
        action="append",
        default=None,
        help="Limita a essas conv IDs (pode repetir). Pra teste.",
    )
    parser.add_argument("-v", "--verbose", action="store_true")
    args = parser.parse_args()

    level = logging.DEBUG if args.verbose else logging.INFO
    logging.basicConfig(level=level, format="%(asctime)s %(levelname)s %(message)s")

    report = asyncio.run(run_asset_download(
        args.raw_dir,
        only_conv_ids=args.only_conv,
    ))
    print("\n" + report.summary())


if __name__ == "__main__":
    main()
