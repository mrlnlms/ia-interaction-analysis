# tests/test_db.py
import pandas as pd
import pytest
from pathlib import Path
from src.db import DuckDBManager


@pytest.fixture
def sample_parquets(tmp_path):
    """Cria parquets de exemplo em tmp_path/unified/."""
    unified = tmp_path / "unified"
    unified.mkdir()

    convs = pd.DataFrame({
        "conversation_id": ["claude_1", "gpt_1"],
        "source": ["claude_ai", "chatgpt"],
        "title": ["Chat A", "Chat B"],
        "created_at": pd.to_datetime(["2026-01-01", "2026-01-02"]),
        "updated_at": pd.to_datetime(["2026-01-01", "2026-01-02"]),
        "message_count": [3, 5],
        "model": ["claude-sonnet-4-6", "gpt-4o"],
    })
    convs.to_parquet(unified / "conversations.parquet")

    msgs = pd.DataFrame({
        "message_id": ["msg_1", "msg_2", "msg_3"],
        "conversation_id": ["claude_1", "claude_1", "gpt_1"],
        "source": ["claude_ai", "claude_ai", "chatgpt"],
        "sequence": [1, 2, 1],
        "role": ["user", "assistant", "user"],
        "content": ["Oi", "Ola!", "Hi"],
        "model": [None, "claude-sonnet-4-6", None],
        "created_at": pd.to_datetime(["2026-01-01 10:00", "2026-01-01 10:01", "2026-01-02 09:00"]),
        "token_count": [None, None, None],
        "word_count": [None, None, None],
    })
    msgs.to_parquet(unified / "messages.parquet")

    return tmp_path


def test_db_query_conversations(sample_parquets):
    db = DuckDBManager(sample_parquets / "unified")
    result = db.query("SELECT count(*) as n FROM conversations")
    assert result["n"].iloc[0] == 2


def test_db_query_messages_by_source(sample_parquets):
    db = DuckDBManager(sample_parquets / "unified")
    result = db.query("SELECT count(*) as n FROM messages WHERE source = 'claude_ai'")
    assert result["n"].iloc[0] == 2


def test_db_query_join(sample_parquets):
    db = DuckDBManager(sample_parquets / "unified")
    result = db.query("""
        SELECT c.title, count(m.message_id) as msg_count
        FROM conversations c
        JOIN messages m ON c.conversation_id = m.conversation_id
        GROUP BY c.title
        ORDER BY msg_count DESC
    """)
    assert len(result) == 2


def test_db_tables_lists_available(sample_parquets):
    db = DuckDBManager(sample_parquets / "unified")
    tables = db.tables()
    assert "conversations" in tables
    assert "messages" in tables


def test_db_context_manager(sample_parquets):
    with DuckDBManager(sample_parquets / "unified") as db:
        result = db.query("SELECT count(*) as n FROM conversations")
        assert result["n"].iloc[0] == 2


def test_db_close(sample_parquets):
    db = DuckDBManager(sample_parquets / "unified")
    db.close()
    with pytest.raises(Exception):
        db.query("SELECT 1")
