"""Download audios + page images do raw NotebookLM mais recente de uma conta."""

import argparse
import asyncio
import json
import sys
from pathlib import Path

from src.extractors.notebooklm.auth import load_context, VALID_ACCOUNTS, ACCOUNT_LANG
from src.extractors.notebooklm.api_client import NotebookLMClient
from src.extractors.notebooklm.batchexecute import load_session
from src.extractors.notebooklm.asset_downloader import download_assets, fetch_text_artifacts, save_notes_and_mindmaps
from src.extractors.notebooklm.orchestrator import ACCOUNT_DIR_MAP


def _find_latest_raw(account: str) -> Path | None:
    base = Path("data/raw/NotebookLM Data") / ACCOUNT_DIR_MAP[account]
    if not base.exists():
        return None
    candidates = sorted(
        [p for p in base.iterdir() if p.is_dir() and len(p.name) == 16 and "T" in p.name],
        key=lambda p: p.stat().st_mtime,
    )
    return candidates[-1] if candidates else None


async def main(raw_dir: Path, account: str):
    context = await load_context(account, headless=True)
    try:
        session = await load_session(context)
        client = NotebookLMClient(context, session, hl=ACCOUNT_LANG[account])
        # Notes + Mind Maps: offline (ja estao no cFji9 capturado)
        nm_stats = save_notes_and_mindmaps(raw_dir)
        # Downloads de midia (audios, videos, slide decks, pages)
        stats = await download_assets(client, raw_dir)
        # Text artifacts (types 2/4/7/9) via v9rmvd
        text_stats = await fetch_text_artifacts(client, raw_dir)
        # Merge
        stats.update(nm_stats)
        stats.update(text_stats)
        stats["errors"].extend(nm_stats.get("errors", []))
        stats["errors"].extend(text_stats.get("errors", []))
        log_path = raw_dir / "assets_log.json"
        log_path.write_text(json.dumps(stats, ensure_ascii=False, indent=2, default=str))
        print(f"\n=== SUMMARY ===")
        print(f"  audios dl:      {stats['audios_downloaded']} skip: {stats['audios_skipped']}")
        print(f"  videos dl:      {stats.get('videos_downloaded',0)} skip: {stats.get('videos_skipped',0)}")
        print(f"  slide decks dl: {stats.get('slide_decks_downloaded',0)} skip: {stats.get('slide_decks_skipped',0)}")
        print(f"  pages dl:       {stats['pages_downloaded']} skip: {stats['pages_skipped']}")
        print(f"  text artifacts: {stats.get('text_artifacts_fetched',0)} skip: {stats.get('text_artifacts_skipped',0)}")
        print(f"  notes saved:    {stats.get('notes_saved',0)} skip: {stats.get('notes_skipped',0)}")
        print(f"  mind maps:      {stats.get('mind_maps_saved',0)} skip: {stats.get('mind_maps_skipped',0)}")
        print(f"  errors:         {len(stats['errors'])}")
    finally:
        await context.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--account", required=True, choices=list(VALID_ACCOUNTS))
    parser.add_argument("raw_dir", nargs="?", default=None)
    args = parser.parse_args()
    if args.raw_dir:
        raw = Path(args.raw_dir)
    else:
        raw = _find_latest_raw(args.account)
        if not raw:
            print(f"Nenhum raw achado pra conta {args.account}")
            sys.exit(1)
        print(f"Usando raw: {raw}")
    asyncio.run(main(raw, args.account))
