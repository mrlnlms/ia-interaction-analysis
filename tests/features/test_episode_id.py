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


def test_cluster_into_episodes():
    from src.features.episode_id import _cluster_into_episodes
    matches = pd.DataFrame({
        "day": [pd.Timestamp("2026-01-15").date()] * 3,
        "source_a": ["claude_ai", "claude_ai", "chatgpt"],
        "source_b": ["chatgpt", "qwen", "qwen"],
        "pair_score": [95, 92, 90],
        "msg_id_a": ["m1", "m1", "m2"],
        "msg_id_b": ["m2", "m4", "m4"],
        "content_a": ["Explain how transformers work"] * 3,
        "content_b": ["Explain how transformers work"] * 3,
    })

    episodes, episode_messages = _cluster_into_episodes(matches)
    assert len(episodes) == 1
    assert episodes.iloc[0]["message_count"] == 3
    assert "content_preview" in episodes.columns
    assert "episode_id" in episodes.columns
    # episode_messages: 3 pares (m1-m2, m1-m4, m2-m4)
    assert len(episode_messages) == 3
    assert "msg_id_a" in episode_messages.columns
    assert "msg_id_b" in episode_messages.columns


def test_cluster_separates_different_prompts():
    from src.features.episode_id import _cluster_into_episodes
    matches = pd.DataFrame({
        "day": [pd.Timestamp("2026-01-15").date()] * 2,
        "source_a": ["claude_ai", "claude_ai"],
        "source_b": ["chatgpt", "chatgpt"],
        "pair_score": [95, 88],
        "msg_id_a": ["m1", "m3"],
        "msg_id_b": ["m2", "m4"],
        "content_a": [
            "Explain how transformers work in neural networks",
            "Recipe for chocolate cake with ganache",
        ],
        "content_b": [
            "Explain how transformers work in neural networks",
            "Recipe for chocolate cake with ganache",
        ],
    })
    episodes, episode_messages = _cluster_into_episodes(matches)
    assert len(episodes) == 2


def test_episode_id_is_deterministic():
    from src.features.episode_id import _cluster_into_episodes
    matches = pd.DataFrame({
        "day": [pd.Timestamp("2026-01-15").date()],
        "source_a": ["claude_ai"],
        "source_b": ["chatgpt"],
        "pair_score": [95],
        "msg_id_a": ["m1"],
        "msg_id_b": ["m2"],
        "content_a": ["Explain transformers"],
        "content_b": ["Explain transformers"],
    })
    ep1, _ = _cluster_into_episodes(matches)
    ep2, _ = _cluster_into_episodes(matches)
    assert ep1.iloc[0]["episode_id"] == ep2.iloc[0]["episode_id"]


@pytest.fixture
def unified_with_episodes(tmp_path):
    conversations = pd.DataFrame({
        "conversation_id": ["c1", "c2", "c3", "c4"],
        "source": ["claude_ai", "chatgpt", "qwen", "chatgpt"],
        "title": ["A", "B", "C", "D"],
        "created_at": pd.to_datetime(["2026-01-15"] * 4),
        "updated_at": pd.to_datetime(["2026-01-15"] * 4),
        "message_count": [1, 1, 1, 1],
        "model": [None] * 4,
        "interaction_type": ["human_ai"] * 4,
    })
    conversations.to_parquet(tmp_path / "conversations.parquet")

    messages = pd.DataFrame({
        "message_id": ["m1", "m2", "m3", "m4"],
        "conversation_id": ["c1", "c2", "c3", "c4"],
        "source": ["claude_ai", "chatgpt", "qwen", "chatgpt"],
        "sequence": [1, 1, 1, 1],
        "role": ["user", "user", "user", "user"],
        "content": [
            "Explain how transformers work in neural networks please",
            "Explain how transformers work in neural networks please",
            "Explain how transformers work in neural networks please",
            "What is the best recipe for chocolate cake with ganache",
        ],
        "model": [None] * 4,
        "created_at": pd.to_datetime([
            "2026-01-15 10:00", "2026-01-15 11:00",
            "2026-01-15 12:00", "2026-01-15 13:00",
        ]),
    })
    messages.to_parquet(tmp_path / "messages.parquet")

    return tmp_path


def test_compute_episodes_integration(unified_with_episodes):
    from src.features.episode_id import compute_episodes
    result = compute_episodes(unified_with_episodes)

    assert "episodes" in result
    assert "episode_messages" in result
    assert "messages_enriched" in result

    assert len(result["episodes"]) == 1
    assert result["episodes"].iloc[0]["message_count"] == 3

    assert len(result["episode_messages"]) == 3
    assert "msg_id_a" in result["episode_messages"].columns

    enriched = result["messages_enriched"]
    assert len(enriched) == 4
    assert enriched[enriched["message_id"] == "m4"]["episode_id"].isna().all()
    assert enriched[enriched["message_id"] == "m1"]["episode_id"].notna().all()


def test_compute_episodes_no_matches(tmp_path):
    conversations = pd.DataFrame({
        "conversation_id": ["c1"],
        "source": ["claude_ai"],
        "title": ["A"],
        "created_at": pd.to_datetime(["2026-01-15"]),
        "updated_at": pd.to_datetime(["2026-01-15"]),
        "message_count": [1],
        "model": [None],
        "interaction_type": ["human_ai"],
    })
    conversations.to_parquet(tmp_path / "conversations.parquet")

    messages = pd.DataFrame({
        "message_id": ["m1"],
        "conversation_id": ["c1"],
        "source": ["claude_ai"],
        "sequence": [1],
        "role": ["user"],
        "content": ["Explain transformers in detail"],
        "model": [None],
        "created_at": pd.to_datetime(["2026-01-15"]),
    })
    messages.to_parquet(tmp_path / "messages.parquet")

    from src.features.episode_id import compute_episodes
    result = compute_episodes(tmp_path)
    assert len(result["episodes"]) == 0
    assert len(result["episode_messages"]) == 0
    assert result["messages_enriched"]["episode_id"].isna().all()


def test_compute_episodes_with_offset(unified_with_episodes):
    """Offset muda o dia ajustado sem quebrar."""
    from src.features.episode_id import compute_episodes

    result = compute_episodes(unified_with_episodes, offset_hours=3)
    # Mesmo resultado — todos os dados sao do mesmo dia e offset nao cruza boundary
    assert len(result["episodes"]) == 1


def test_compute_episodes_idempotent(unified_with_episodes):
    from src.features.episode_id import compute_episodes
    result1 = compute_episodes(unified_with_episodes)
    result1["messages_enriched"].to_parquet(
        unified_with_episodes / "messages.parquet", index=False
    )
    result2 = compute_episodes(unified_with_episodes)
    enriched = result2["messages_enriched"]
    assert enriched.columns.tolist().count("episode_id") == 1
    assert len(result2["episodes"]) == len(result1["episodes"])
