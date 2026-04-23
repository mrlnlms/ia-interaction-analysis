"""Testes de dom_voice.py — detecao e DOM scrape de voice mode."""

import pytest

from src.extractors.chatgpt.dom_voice import detect_voice_candidates
from tests.extractors.chatgpt.conftest import load_fixture


def test_detect_voice_candidates_flags_above_threshold():
    raw = {"conversations": {"conv-voice": load_fixture("conversation_with_voice_placeholders")}}
    candidates = detect_voice_candidates(raw, threshold=0.5)
    assert "conv-voice" in candidates


def test_detect_voice_candidates_ignores_mostly_text():
    raw = {"conversations": {"conv-normal": load_fixture("conversation_mostly_text")}}
    candidates = detect_voice_candidates(raw, threshold=0.5)
    assert candidates == []


def test_detect_voice_candidates_custom_threshold():
    """Conv com 66% placeholder passa em threshold 0.5 mas nao em 0.9."""
    raw = {"conversations": {"conv-voice": load_fixture("conversation_with_voice_placeholders")}}
    assert "conv-voice" in detect_voice_candidates(raw, threshold=0.5)
    assert "conv-voice" not in detect_voice_candidates(raw, threshold=0.9)
