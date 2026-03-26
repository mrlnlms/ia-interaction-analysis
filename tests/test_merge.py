# tests/test_merge.py
import pandas as pd
import pytest
from pathlib import Path
from src.merge import merge_processed


@pytest.fixture
def processed_dir(tmp_path):
    """Cria parquets por fonte em tmp_path/processed/."""
    processed = tmp_path / "processed"
    processed.mkdir()

    claude_convs = pd.DataFrame({
        "conversation_id": ["claude_1"],
        "source": ["claude_ai"],
        "title": ["Chat A"],
        "created_at": pd.to_datetime(["2026-01-01"]),
        "updated_at": pd.to_datetime(["2026-01-01"]),
        "message_count": [3],
        "model": ["claude-sonnet-4-6"],
    })
    claude_convs.to_parquet(processed / "claude_ai_conversations.parquet")

    gpt_convs = pd.DataFrame({
        "conversation_id": ["gpt_1"],
        "source": ["chatgpt"],
        "title": ["Chat B"],
        "created_at": pd.to_datetime(["2026-01-02"]),
        "updated_at": pd.to_datetime(["2026-01-02"]),
        "message_count": [5],
        "model": ["gpt-4o"],
    })
    gpt_convs.to_parquet(processed / "chatgpt_conversations.parquet")

    return tmp_path


def test_merge_combines_sources(processed_dir):
    unified = processed_dir / "unified"
    merge_processed(processed_dir / "processed", unified)
    df = pd.read_parquet(unified / "conversations.parquet")
    assert len(df) == 2
    assert set(df["source"]) == {"claude_ai", "chatgpt"}


def test_merge_creates_output_dir(processed_dir):
    unified = processed_dir / "unified"
    assert not unified.exists()
    merge_processed(processed_dir / "processed", unified)
    assert unified.exists()
