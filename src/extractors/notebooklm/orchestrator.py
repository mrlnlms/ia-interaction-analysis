"""Orchestrator: auth + discovery + fetcher. Asset download fica separado."""

import asyncio
import json
from datetime import datetime, timezone
from pathlib import Path

from src.extractors.notebooklm.auth import load_context, ACCOUNT_LANG
from src.extractors.notebooklm.api_client import NotebookLMClient
from src.extractors.notebooklm.batchexecute import load_session
from src.extractors.notebooklm.discovery import discover
from src.extractors.notebooklm.fetcher import fetch_notebook


ACCOUNT_DIR_MAP = {
    "hello": "hello.marlonlemes",
    "marloon": "marloonlemes",
}


def _account_dir(account: str) -> Path:
    return Path("data/raw/NotebookLM Data") / ACCOUNT_DIR_MAP[account]


def _make_output_dir(account: str) -> Path:
    ts = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H-%M")
    return _account_dir(account) / ts


async def run_export(
    account: str,
    full: bool = False,
    smoke_limit: int | None = None,
) -> Path:
    started_at = datetime.now(timezone.utc)
    output_dir = _make_output_dir(account)
    output_dir.mkdir(parents=True, exist_ok=True)
    print(f"Account: {account} ({ACCOUNT_LANG[account]})")
    print(f"Raw output: {output_dir}")

    context = await load_context(account, headless=True)
    try:
        session = await load_session(context)
        client = NotebookLMClient(context, session, hl=ACCOUNT_LANG[account])

        # Discovery
        nbs = await discover(client, output_dir)
        if smoke_limit is not None:
            nbs = nbs[:smoke_limit]
            print(f"SMOKE: limitado a {smoke_limit} notebooks")

        # Fetch incremental: skip-existing via _account_dir anterior
        # Por simplicidade, reuse simples: se o arquivo ja existe NO dir atual, skip
        # (pra integracao com dumps anteriores, futuro reconciler pode copiar)
        print(f"\nFetching {len(nbs)} notebooks...")
        all_stats = []
        for i, nb in enumerate(nbs):
            s = await fetch_notebook(client, nb["uuid"], nb["title"], output_dir)
            all_stats.append(s)
            marker = "ok" if not s["rpcs_errors"] else f"err={len(s['rpcs_errors'])}"
            print(
                f"  [{i+1}/{len(nbs)}] {nb['uuid'][:8]} {nb['title'][:40]!r} "
                f"— {marker}, sources={s['sources_fetched']}/{s['n_source_uuids']}"
            )

        # Log resumo
        log = {
            "started_at": started_at.isoformat(),
            "finished_at": datetime.now(timezone.utc).isoformat(),
            "account": account,
            "hl": ACCOUNT_LANG[account],
            "smoke_limit": smoke_limit,
            "totals": {
                "notebooks_discovered": len(nbs),
                "notebooks_fetched": len(all_stats),
                "sources_fetched_total": sum(s["sources_fetched"] for s in all_stats),
                "source_uuids_seen": sum(s["n_source_uuids"] for s in all_stats),
                "rpcs_ok_total": sum(s["rpcs_ok"] for s in all_stats),
                "rpcs_empty_total": sum(s["rpcs_empty"] for s in all_stats),
                "notebooks_with_errors": sum(1 for s in all_stats if s["rpcs_errors"]),
            },
            "errors_sample": [s for s in all_stats if s["rpcs_errors"] or s["sources_errors"]][:10],
        }
        with open(output_dir / "capture_log.json", "w", encoding="utf-8") as f:
            json.dump(log, f, ensure_ascii=False, indent=2)

        print()
        print("=== SUMMARY ===")
        print(json.dumps(log["totals"], indent=2))
        print(f"\nRaw em: {output_dir}")
        print(f"Proximo passo: python scripts/notebooklm-download-assets.py --account {account}")
        return output_dir
    finally:
        await context.close()
