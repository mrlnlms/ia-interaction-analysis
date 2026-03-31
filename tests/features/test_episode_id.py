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


@pytest.fixture
def candidates_df():
    """Candidatos pre-filtrados pra testar matching."""
    return pd.DataFrame({
        "message_id": ["m1", "m2", "m3", "m4"],
        "conversation_id": ["c1", "c2", "c3", "c4"],
        "source": ["claude_ai", "chatgpt", "claude_ai", "qwen"],
        "content": [
            "Explain how transformers work in neural networks",
            "Explain how transformers work in neural networks",
            "What is the weather today",
            "Explain how transformers work in neural networks",
        ],
        "created_at": pd.to_datetime([
            "2026-01-15 10:00", "2026-01-15 11:00",
            "2026-01-15 14:00", "2026-01-15 15:00",
        ]),
        "day": [pd.Timestamp("2026-01-15").date()] * 4,
    })


def test_find_matches_cross_platform(candidates_df):
    from src.features.episode_id import _find_matches
    matches = _find_matches(candidates_df)
    assert len(matches) == 3
    assert all(matches["pair_score"] >= 70)


def test_find_matches_same_source_excluded(candidates_df):
    from src.features.episode_id import _find_matches
    matches = _find_matches(candidates_df)
    for _, row in matches.iterrows():
        assert row["source_a"] != row["source_b"]


def test_find_matches_no_matches():
    from src.features.episode_id import _find_matches
    candidates = pd.DataFrame({
        "message_id": ["m1", "m2"],
        "conversation_id": ["c1", "c2"],
        "source": ["claude_ai", "chatgpt"],
        "content": ["Explain transformers in detail", "What is the weather today please"],
        "created_at": pd.to_datetime(["2026-01-15", "2026-01-15"]),
        "day": [pd.Timestamp("2026-01-15").date()] * 2,
    })
    matches = _find_matches(candidates)
    assert len(matches) == 0
