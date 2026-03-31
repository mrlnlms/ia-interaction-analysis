# tests/features/test_episode_id.py
import pandas as pd
import pytest
from pathlib import Path
from src.features.episode_id import _get_candidate_messages


@pytest.fixture
def unified_dir(tmp_path):
    """Cria messages + conversations minimos em tmp_path."""
    conversations = pd.DataFrame({
        "conversation_id": ["c1", "c2", "c3"],
        "source": ["claude_ai", "chatgpt", "claude_code"],
        "title": ["A", "B", "C"],
        "created_at": pd.to_datetime(["2026-01-15", "2026-01-15", "2026-01-15"]),
        "updated_at": pd.to_datetime(["2026-01-15", "2026-01-15", "2026-01-15"]),
        "message_count": [2, 2, 2],
        "model": [None, None, None],
        "interaction_type": ["human_ai", "human_ai", "ai_ai"],
    })
    conversations.to_parquet(tmp_path / "conversations.parquet")

    messages = pd.DataFrame({
        "message_id": ["m1", "m2", "m3", "m4", "m5", "m6"],
        "conversation_id": ["c1", "c1", "c2", "c2", "c3", "c3"],
        "source": ["claude_ai", "claude_ai", "chatgpt", "chatgpt", "claude_code", "claude_code"],
        "sequence": [1, 2, 1, 2, 1, 2],
        "role": ["user", "assistant", "user", "assistant", "user", "assistant"],
        "content": [
            "Explain how transformers work in detail",
            "Transformers are...",
            "ok",
            "Sure thing",
            "Explain how transformers work in detail",
            "Transformers are...",
        ],
        "model": [None] * 6,
        "created_at": pd.to_datetime(["2026-01-15"] * 6),
    })
    messages.to_parquet(tmp_path / "messages.parquet")

    return tmp_path


def test_candidate_messages_filters_correctly(unified_dir):
    """Filtra: role=user, >20 chars, interaction_type=human_ai."""
    candidates = _get_candidate_messages(unified_dir)
    assert len(candidates) == 1
    assert candidates.iloc[0]["message_id"] == "m1"
    assert "day" in candidates.columns
