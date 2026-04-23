"""Pass 2 — DOM scrape pras convs candidatas a voice mode.

Estrategia:
  1. detect_voice_candidates: heuristica no raw (>= threshold% msgs sem text)
  2. capture_voice_dom: pra cada candidato, abre Playwright page e extrai texto

Fase 0 (pre-requisito): rodar scripts/dev/inspect-chatgpt-voice-dom.py
pra descobrir seletores CSS corretos. Popular SELECTORS abaixo com resultado.
"""

import logging
from typing import Iterable

from src.extractors.chatgpt.models import VoiceCapture, VoiceMessage

logger = logging.getLogger(__name__)


# Seletores CSS descobertos via Fase 0. Lista por key = fallback chain.
# TODO(fase-0): atualizar com seletores reais apos inspect-chatgpt-voice-dom.py.
SELECTORS = {
    "message_container": ["[data-message-author-role]"],
    "role_attribute": ["data-message-author-role"],
    "voice_mic_icon": [
        '[aria-label*="microphone" i]',
        'svg[class*="mic" i]',
        '[data-testid="voice-indicator"]',
    ],
    "voice_duration_text": [
        "span.flex-shrink-0",  # chute, Fase 0 confirma
    ],
    "message_text": [
        "div.markdown",
        "div.whitespace-pre-wrap",
    ],
}


def detect_voice_candidates(raw: dict, threshold: float = 0.5) -> list[str]:
    """Identifica conv IDs com >= threshold% msgs sem text.

    Args:
        raw: dict com {'conversations': {id: conv_dict}}.
        threshold: float 0-1, % minimo de msgs sem text pra flagear.

    Returns:
        Lista de conv IDs candidatos.
    """
    candidates = []
    for conv_id, conv in raw.get("conversations", {}).items():
        mapping = conv.get("mapping", {})
        msg_nodes = [n for n in mapping.values() if n.get("message")]
        if not msg_nodes:
            continue

        no_text_count = sum(1 for n in msg_nodes if not _has_text_content(n))
        ratio = no_text_count / len(msg_nodes)
        if ratio >= threshold:
            candidates.append(conv_id)
            logger.info(f"Voice candidate: {conv_id} ({no_text_count}/{len(msg_nodes)} sem text)")
    return candidates


def _has_text_content(mapping_node: dict) -> bool:
    """True se a msg do node tem parts com texto nao-vazio."""
    msg = mapping_node.get("message") or {}
    content = msg.get("content") or {}
    parts = content.get("parts") or []
    for part in parts:
        if isinstance(part, str) and part.strip():
            return True
        if isinstance(part, dict) and part.get("content_type") == "text" and part.get("text"):
            return True
    return False
