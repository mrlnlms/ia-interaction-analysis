"""Asset downloader NotebookLM: audios (gArtLc URLs) + page images (hizoJc URLs).

Audios usam redirect chain (lh3→rd-notebooklm→googlevideo) — timeout 120s.
Page images sao thumbnails diretos (menor, rapido).
"""

import asyncio
import json
import re
from pathlib import Path

from src.extractors.notebooklm.api_client import NotebookLMClient


# Padroes de URLs Google que servem conteudo real do NotebookLM
NBLM_URL_RE = re.compile(
    r'https://lh3\.googleusercontent\.com/notebooklm/[^"\\,\s\'<>]+'
)


def _extract_audio_urls(audios_raw) -> list[dict]:
    """Do gArtLc response extrai lista de [{id, title, type, url}]."""
    if not isinstance(audios_raw, list) or not audios_raw:
        return []
    # Schema: data[0] = lista de audio overviews
    audios = audios_raw[0] if isinstance(audios_raw[0], list) else []
    out = []
    for ao in audios:
        if not isinstance(ao, list) or len(ao) < 5:
            continue
        ao_id = ao[0] if isinstance(ao[0], str) else ""
        title = ao[1] if isinstance(ao[1], str) else ""
        ao_type = ao[2] if isinstance(ao[2], int) else 0
        serialized = json.dumps(ao, default=str)
        urls = NBLM_URL_RE.findall(serialized)
        url = urls[0].replace("\\u003d", "=").replace("\\u0026", "&") if urls else None
        out.append({"id": ao_id, "title": title, "type": ao_type, "url": url})
    return out


def _extract_page_images(source_content_raw) -> list[dict]:
    """Do hizoJc response extrai [{page_uuid, url, start_offset}] de paginas renderizadas.

    Chunks com URL em vez de texto representam paginas renderizadas de PDFs.
    Schema observado: chunk = [start, end, [[[start, end, null, [URL, null, page_uuid]]]]]
    """
    if not isinstance(source_content_raw, list) or len(source_content_raw) < 4:
        return []
    # data[3][0][0] = lista de chunks
    try:
        chunks = source_content_raw[3][0][0]
    except (IndexError, TypeError):
        return []
    if not isinstance(chunks, list):
        return []
    pages = []
    for chunk in chunks:
        if not isinstance(chunk, list) or len(chunk) < 3:
            continue
        start = chunk[0]
        inner = chunk[2]
        if not isinstance(inner, list) or not inner:
            continue
        first = inner[0]
        if not isinstance(first, list) or not first:
            continue
        f0 = first[0]
        # Imagem: f0 = [start, end, null, [URL, null, page_uuid]]
        if isinstance(f0, list) and len(f0) >= 4 and isinstance(f0[3], list) and f0[3]:
            url = f0[3][0] if isinstance(f0[3][0], str) else None
            if url and "googleusercontent.com/notebooklm" in url:
                page_uuid = f0[3][2] if len(f0[3]) > 2 and isinstance(f0[3][2], str) else None
                clean = url.replace("\\u003d", "=").replace("\\u0026", "&")
                pages.append({"page_uuid": page_uuid, "url": clean, "start_offset": start})
    return pages


async def download_assets(
    client: NotebookLMClient,
    raw_dir: Path,
    concurrency: int = 8,
    skip_existing: bool = True,
) -> dict:
    """Varre notebooks/*.json + sources/*.json, baixa audios e page images."""
    assets_dir = raw_dir / "assets"
    assets_dir.mkdir(parents=True, exist_ok=True)

    stats = {"audios_downloaded": 0, "audios_skipped": 0,
             "pages_downloaded": 0, "pages_skipped": 0,
             "errors": []}

    # Coleta URLs: (url, filename, kind)
    targets: list[tuple[str, Path, str]] = []

    # Audios de notebooks/*.json
    nb_dir = raw_dir / "notebooks"
    if nb_dir.exists():
        for jp in nb_dir.glob("*.json"):
            try:
                with open(jp, encoding="utf-8") as f:
                    nb = json.load(f)
            except Exception:
                continue
            audios = _extract_audio_urls(nb.get("audios"))
            nb_uuid = nb.get("uuid", jp.stem)
            for a in audios:
                if not a.get("url"):
                    continue
                ext = ".m4a"  # audios NotebookLM sao m4a
                fname = assets_dir / f"audio_{nb_uuid}_{a['id']}{ext}"
                targets.append((a["url"], fname, "audio"))

    # Page images de sources/*.json
    src_dir = raw_dir / "sources"
    if src_dir.exists():
        for jp in src_dir.glob("*.json"):
            try:
                with open(jp, encoding="utf-8") as f:
                    s = json.load(f)
            except Exception:
                continue
            pages = _extract_page_images(s.get("raw"))
            suid = s.get("source_uuid", jp.stem)
            pages_dir = assets_dir / f"source_{suid}"
            for i, p in enumerate(pages):
                ext = ".webp"  # thumbnails NotebookLM
                fname = pages_dir / f"page_{i:03d}_{p.get('page_uuid', 'x')}{ext}"
                targets.append((p["url"], fname, "page"))

    print(f"Encontrados {len(targets)} assets pra baixar")

    sem = asyncio.Semaphore(concurrency)

    async def _one(url: str, fname: Path, kind: str):
        fname.parent.mkdir(parents=True, exist_ok=True)
        if skip_existing and fname.exists() and fname.stat().st_size > 0:
            stats[f"{'audios' if kind == 'audio' else 'pages'}_skipped"] += 1
            return
        async with sem:
            try:
                # audios: redirect chain lh3→rd-notebooklm→googlevideo as vezes emperra.
                # 300s cobre p95; 180s tinha 7% timeout em hello
                timeout = 300000 if kind == "audio" else 60000
                blob = await client.download_asset(url, timeout_ms=timeout)
                if blob is None:
                    stats["errors"].append((str(fname.name), "HTTP error"))
                    return
                fname.write_bytes(blob)
                stats[f"{'audios' if kind == 'audio' else 'pages'}_downloaded"] += 1
            except Exception as e:
                stats["errors"].append((str(fname.name), str(e)[:150]))

    await asyncio.gather(*(_one(u, f, k) for u, f, k in targets))
    return stats
