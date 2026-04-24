"""Asset downloader NotebookLM: audios (gArtLc URLs) + page images (hizoJc URLs) +
video overviews (type=8) + source texts reconstruidos.

Audios (type=1): lh3→rd-notebooklm→googlevideo redirect chain, timeout 300s.
Video Overviews (type=8): mp4 direto de contribution.usercontent.google.com.
Slides PNG separados (1376x768), texto descriptivo + texto textual por slide.
Page images (hizoJc): thumbnails diretos.
"""

import asyncio
import json
import re
from pathlib import Path

from src.extractors.notebooklm.api_client import NotebookLMClient


# URLs lh3 servem audio overview tipo podcast (type=1) + slides PNG de video overview (type=8)
NBLM_URL_RE = re.compile(
    r'https://lh3\.googleusercontent\.com/notebooklm/[^"\\,\s\'<>]+'
)
# URLs contribution.usercontent servem o video/audio REAL do Video Overview (type=8)
CONTRIB_URL_RE = re.compile(
    r'https://contribution\.usercontent\.google\.com/download\?[^"\\,\s\'<>]+'
)


# Tipos de audio overview:
#   1 = Audio Overview (podcast m4a, 2 hosts conversando)
#   8 = Video Overview (mp4 com slides + narracao)
#   2, 4, 9 = variantes/status internos (sem URL publica)
TYPE_AUDIO = 1
TYPE_VIDEO = 8


def _extract_audio_overviews(audios_raw) -> list[dict]:
    """type=1 (Audio Overview / podcast). Pega primeira URL lh3."""
    if not isinstance(audios_raw, list) or not audios_raw:
        return []
    audios = audios_raw[0] if isinstance(audios_raw[0], list) else []
    out = []
    for ao in audios:
        if not isinstance(ao, list) or len(ao) < 5:
            continue
        ao_type = ao[2] if isinstance(ao[2], int) else 0
        if ao_type != TYPE_AUDIO:
            continue
        ao_id = ao[0] if isinstance(ao[0], str) else ""
        title = ao[1] if isinstance(ao[1], str) else ""
        serialized = json.dumps(ao, default=str)
        urls = NBLM_URL_RE.findall(serialized)
        url = urls[0].replace("\\u003d", "=").replace("\\u0026", "&") if urls else None
        if not ao_id:
            continue
        out.append({"id": ao_id, "title": title, "type": ao_type, "url": url})
    return out


def _extract_video_overviews(audios_raw) -> list[dict]:
    """type=8 (Video Overview). Estrutura em ao[16]:
        [
            [null, 'pt-BR'],
            title,
            [ ...slides internos do video... ],         # ignorados: sao renders do mp4
            'https://contribution.usercontent.google.com/download?c=...',  # video url
            'https://contribution.usercontent.google.com/download?c=...',  # audio url
        ]

    Retorna [{id, title, video_url, audio_url}]. Video e video, slides nao
    vem daqui — Slide Deck e feature separada do NotebookLM.
    """
    if not isinstance(audios_raw, list) or not audios_raw:
        return []
    audios = audios_raw[0] if isinstance(audios_raw[0], list) else []
    out = []
    for ao in audios:
        if not isinstance(ao, list) or len(ao) < 5:
            continue
        ao_type = ao[2] if isinstance(ao[2], int) else 0
        if ao_type != TYPE_VIDEO:
            continue
        ao_id = ao[0] if isinstance(ao[0], str) else ""
        title = ao[1] if isinstance(ao[1], str) else ""
        if not ao_id or len(ao) < 17:
            continue
        block = ao[16]
        if not isinstance(block, list) or len(block) < 4:
            continue
        video_url = None
        audio_url = None
        if isinstance(block[-2], str) and "contribution.usercontent" in block[-2]:
            video_url = block[-2]
        if isinstance(block[-1], str) and "contribution.usercontent" in block[-1]:
            audio_url = block[-1]
        if not video_url or not audio_url:
            serialized = json.dumps(ao, default=str)
            urls = CONTRIB_URL_RE.findall(serialized)
            if urls:
                video_url = video_url or urls[0]
                if len(urls) > 1:
                    audio_url = audio_url or urls[1]
        out.append({
            "id": ao_id,
            "title": title,
            "type": ao_type,
            "video_url": video_url,
            "audio_url": audio_url,
        })
    return out


def _extract_audio_urls(audios_raw) -> list[dict]:
    """Retro-compat: retorna audio overviews (type=1) apenas.
    Mantido pra scripts existentes; novos fluxos usam _extract_audio_overviews e _extract_video_overviews.
    """
    return _extract_audio_overviews(audios_raw)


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
    """Varre notebooks/*.json + sources/*.json, baixa audios + video overviews + page images."""
    assets_dir = raw_dir / "assets"
    assets_dir.mkdir(parents=True, exist_ok=True)

    stats = {
        "audios_downloaded": 0, "audios_skipped": 0,
        "videos_downloaded": 0, "videos_skipped": 0,
        "pages_downloaded": 0, "pages_skipped": 0,
        "errors": [],
    }

    # Coleta (url, filename, kind) — kind: audio, video, slide, page
    targets: list[tuple[str, Path, str]] = []

    nb_dir = raw_dir / "notebooks"
    if nb_dir.exists():
        for jp in nb_dir.glob("*.json"):
            try:
                with open(jp, encoding="utf-8") as f:
                    nb = json.load(f)
            except Exception:
                continue
            nb_uuid = nb.get("uuid", jp.stem)
            audios_raw = nb.get("audios")

            # Audio Overviews (podcast m4a)
            for a in _extract_audio_overviews(audios_raw):
                if not a.get("url"):
                    continue
                fname = assets_dir / f"audio_{nb_uuid}_{a['id']}.m4a"
                targets.append((a["url"], fname, "audio"))

            # Video Overviews (mp4 + audio separado se houver)
            for v in _extract_video_overviews(audios_raw):
                vid_dir = assets_dir / "video_overviews" / f"{nb_uuid}_{v['id']}"
                vid_dir.mkdir(parents=True, exist_ok=True)
                if v.get("video_url"):
                    targets.append((v["video_url"], vid_dir / "video.mp4", "video"))
                # audio.m4a separado quando API expoe URL diferente
                if v.get("audio_url") and v["audio_url"] != v.get("video_url"):
                    targets.append((v["audio_url"], vid_dir / "audio.m4a", "video"))

    # Page images de sources/*.json (PDF rendered pages)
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
                fname = pages_dir / f"page_{i:03d}_{p.get('page_uuid', 'x')}.webp"
                targets.append((p["url"], fname, "page"))

    print(f"Encontrados {len(targets)} assets pra baixar "
          f"(audios, videos mp4, slides PNG, pages webp)")

    sem = asyncio.Semaphore(concurrency)

    # Timeout por kind (ms)
    KIND_TIMEOUT = {"audio": 300000, "video": 600000, "page": 60000}
    # Stat bucket por kind
    KIND_STAT = {
        "audio": ("audios_downloaded", "audios_skipped"),
        "video": ("videos_downloaded", "videos_skipped"),
        "page": ("pages_downloaded", "pages_skipped"),
    }

    async def _one(url: str, fname: Path, kind: str):
        fname.parent.mkdir(parents=True, exist_ok=True)
        dl_key, skip_key = KIND_STAT[kind]
        if skip_existing and fname.exists() and fname.stat().st_size > 0:
            stats[skip_key] += 1
            return
        async with sem:
            try:
                timeout = KIND_TIMEOUT[kind]
                blob = await client.download_asset(url, timeout_ms=timeout)
                if blob is None:
                    stats["errors"].append((str(fname.name), f"{kind} HTTP error"))
                    return
                fname.write_bytes(blob)
                stats[dl_key] += 1
            except Exception as e:
                stats["errors"].append((str(fname.name), f"{kind}: {str(e)[:150]}"))

    await asyncio.gather(*(_one(u, f, k) for u, f, k in targets))
    return stats


