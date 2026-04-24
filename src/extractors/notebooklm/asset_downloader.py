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
            [null, 'pt-BR'],                                         # header
            title,
            [
                [[slide_url_png, W, H], alt_description, slide_text], # slide 1
                [[slide_url_png, W, H], alt_description, slide_text], # slide 2
                ...
            ],
            'https://contribution.usercontent.google.com/download?c=...',  # video url
            'https://contribution.usercontent.google.com/download?c=...',  # audio url (talvez)
        ]
    Retorna [{id, title, video_url, audio_url, slides: [{url, alt, text}]}].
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
        # block[2] = lista de slides
        slides_raw = block[2] if len(block) > 2 and isinstance(block[2], list) else []
        slides = []
        for s in slides_raw:
            if not isinstance(s, list) or not s:
                continue
            url_group = s[0] if isinstance(s[0], list) and s[0] else None
            if not url_group:
                continue
            s_url = url_group[0] if isinstance(url_group[0], str) else None
            if not s_url:
                continue
            alt = s[1] if len(s) > 1 and isinstance(s[1], str) else ""
            text = s[2] if len(s) > 2 and isinstance(s[2], str) else ""
            slides.append({
                "url": s_url.replace("\\u003d", "=").replace("\\u0026", "&"),
                "alt": alt,
                "text": text,
            })
        # Video/audio URLs nos ultimos 2 elementos de ao[16]
        video_url = None
        audio_url = None
        if len(block) >= 4 and isinstance(block[-2], str) and "contribution.usercontent" in block[-2]:
            video_url = block[-2]
        if len(block) >= 4 and isinstance(block[-1], str) and "contribution.usercontent" in block[-1]:
            audio_url = block[-1]
        # Fallback: usar regex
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
            "slides": slides,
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
        "video_slides_downloaded": 0, "video_slides_skipped": 0,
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

            # Video Overviews (mp4 + slides + texto)
            for v in _extract_video_overviews(audios_raw):
                vid_dir = assets_dir / "video_overviews" / f"{nb_uuid}_{v['id']}"
                vid_dir.mkdir(parents=True, exist_ok=True)

                # video.mp4
                if v.get("video_url"):
                    fname = vid_dir / "video.mp4"
                    targets.append((v["video_url"], fname, "video"))
                # audio.m4a (se separado)
                if v.get("audio_url") and v["audio_url"] != v.get("video_url"):
                    fname = vid_dir / "audio.m4a"
                    targets.append((v["audio_url"], fname, "video"))

                # slides PNG
                slides_dir = vid_dir / "slides"
                slides_dir.mkdir(parents=True, exist_ok=True)
                for i, s in enumerate(v["slides"]):
                    fname = slides_dir / f"slide_{i:02d}.png"
                    targets.append((s["url"], fname, "slide"))

                # text.md + meta.json (offline, nao vai pros targets)
                md_lines = [f"# {v['title']}\n"]
                for i, s in enumerate(v["slides"]):
                    md_lines.append(f"\n## Slide {i+1}\n")
                    if s["alt"]:
                        md_lines.append(f"**alt**: {s['alt']}\n")
                    if s["text"]:
                        md_lines.append(f"\n{s['text']}\n")
                (vid_dir / "text.md").write_text("\n".join(md_lines), encoding="utf-8")
                (vid_dir / "meta.json").write_text(json.dumps({
                    "notebook_uuid": nb_uuid,
                    "audio_id": v["id"],
                    "title": v["title"],
                    "type": v["type"],
                    "video_url": v.get("video_url"),
                    "audio_url": v.get("audio_url"),
                    "slides_count": len(v["slides"]),
                    "slides_meta": [
                        {"idx": i, "alt": s["alt"], "text_len": len(s["text"])}
                        for i, s in enumerate(v["slides"])
                    ],
                }, ensure_ascii=False, indent=2), encoding="utf-8")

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
    KIND_TIMEOUT = {"audio": 300000, "video": 600000, "slide": 60000, "page": 60000}
    # Stat bucket por kind
    KIND_STAT = {
        "audio": ("audios_downloaded", "audios_skipped"),
        "video": ("videos_downloaded", "videos_skipped"),
        "slide": ("video_slides_downloaded", "video_slides_skipped"),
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


def build_pptx_from_slides(vid_dir: Path) -> Path | None:
    """Monta .pptx a partir dos slides PNG + meta.json de um Video Overview.

    Cada slide vira um slide do PPT com imagem full-bleed (16:9). Alt + texto
    do slide viram speaker notes.
    """
    try:
        from pptx import Presentation
        from pptx.util import Inches, Pt
    except ImportError:
        return None

    meta_path = vid_dir / "meta.json"
    slides_dir = vid_dir / "slides"
    if not (meta_path.exists() and slides_dir.exists()):
        return None
    meta = json.loads(meta_path.read_text(encoding="utf-8"))
    slides_meta = meta.get("slides_meta", [])
    slide_files = sorted(slides_dir.glob("slide_*.png"))
    if not slide_files:
        return None

    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # Slide 0: titulo
    title_slide = prs.slides.add_slide(prs.slide_layouts[5])
    title_slide.shapes.title.text = meta.get("title", "Video Overview")
    if title_slide.shapes.title.text_frame.paragraphs:
        title_slide.shapes.title.text_frame.paragraphs[0].font.size = Pt(40)

    # Ler text.md uma vez pra parsear por slide
    text_md_content = ""
    text_md = vid_dir / "text.md"
    if text_md.exists():
        text_md_content = text_md.read_text(encoding="utf-8")

    for i, img_path in enumerate(slide_files):
        slide = prs.slides.add_slide(blank_layout)
        slide.shapes.add_picture(
            str(img_path), 0, 0,
            width=prs.slide_width, height=prs.slide_height,
        )
        # Speaker notes
        notes_parts = []
        if i < len(slides_meta):
            sm = slides_meta[i]
            if sm.get("alt"):
                notes_parts.append(f"ALT: {sm['alt']}")
        if text_md_content:
            marker = f"## Slide {i+1}\n"
            next_marker = f"## Slide {i+2}\n"
            if marker in text_md_content:
                seg = text_md_content.split(marker, 1)[1]
                if next_marker in seg:
                    seg = seg.split(next_marker, 1)[0]
                notes_parts.append(seg.strip())
        if notes_parts:
            slide.notes_slide.notes_text_frame.text = "\n\n".join(notes_parts)

    out_path = vid_dir / "presentation.pptx"
    prs.save(str(out_path))
    return out_path


def build_all_pptx(raw_dir: Path) -> dict:
    """Varre assets/video_overviews/ e gera .pptx pra cada Video Overview."""
    vo_root = raw_dir / "assets" / "video_overviews"
    stats = {"generated": 0, "skipped_existing": 0, "errors": []}
    if not vo_root.exists():
        return stats
    for vid_dir in sorted(vo_root.iterdir()):
        if not vid_dir.is_dir():
            continue
        out_path = vid_dir / "presentation.pptx"
        if out_path.exists():
            stats["skipped_existing"] += 1
            continue
        try:
            result = build_pptx_from_slides(vid_dir)
            if result:
                stats["generated"] += 1
            else:
                stats["errors"].append((vid_dir.name, "sem slides ou meta"))
        except Exception as e:
            stats["errors"].append((vid_dir.name, str(e)[:150]))
    return stats
