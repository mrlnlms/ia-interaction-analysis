"""Testes para src.merge.upsert_unified — escrita atomica e append/replace por conversation_id."""

import pandas as pd
import pytest
from pathlib import Path


def test_upsert_adds_new_conversation(tmp_path):
    """Conversa nova e adicionada sem afetar outras."""
    unified = tmp_path / "unified"
    unified.mkdir()

    existing = pd.DataFrame([
        {"conversation_id": "c1", "source": "claude_code", "message_count": 5},
        {"conversation_id": "c2", "source": "claude_code", "message_count": 10},
    ])
    existing.to_parquet(unified / "conversations.parquet")

    new = pd.DataFrame([
        {"conversation_id": "c3", "source": "claude_code", "message_count": 3},
    ])

    from src.merge import upsert_unified
    upsert_unified(unified, {"conversations": new})

    result = pd.read_parquet(unified / "conversations.parquet")
    assert len(result) == 3
    assert set(result["conversation_id"]) == {"c1", "c2", "c3"}


def test_upsert_replaces_existing_conversation(tmp_path):
    """Conversa que ja existe e substituida (versao nova prevalece)."""
    unified = tmp_path / "unified"
    unified.mkdir()

    pd.DataFrame([
        {"conversation_id": "c1", "source": "claude_code", "message_count": 5},
    ]).to_parquet(unified / "conversations.parquet")

    new = pd.DataFrame([
        {"conversation_id": "c1", "source": "claude_code", "message_count": 20},
    ])

    from src.merge import upsert_unified
    upsert_unified(unified, {"conversations": new})

    result = pd.read_parquet(unified / "conversations.parquet")
    assert len(result) == 1
    assert result.iloc[0]["message_count"] == 20


def test_upsert_messages_removes_all_old_msgs_of_updated_conv(tmp_path):
    """Ao atualizar conversa, todas msgs antigas sao removidas e novas inseridas."""
    unified = tmp_path / "unified"
    unified.mkdir()

    pd.DataFrame([
        {"message_id": "m1", "conversation_id": "c1", "content": "old1"},
        {"message_id": "m2", "conversation_id": "c1", "content": "old2"},
        {"message_id": "m3", "conversation_id": "c2", "content": "other"},
    ]).to_parquet(unified / "messages.parquet")

    new = pd.DataFrame([
        {"message_id": "m1", "conversation_id": "c1", "content": "new1"},
        {"message_id": "m2", "conversation_id": "c1", "content": "new2"},
        {"message_id": "m4", "conversation_id": "c1", "content": "new3"},
    ])

    from src.merge import upsert_unified
    upsert_unified(unified, {"messages": new})

    result = pd.read_parquet(unified / "messages.parquet")
    c1_msgs = result[result["conversation_id"] == "c1"]
    assert len(c1_msgs) == 3
    assert set(c1_msgs["content"]) == {"new1", "new2", "new3"}
    assert (result[result["conversation_id"] == "c2"]["content"] == "other").all()


def test_upsert_creates_parquet_if_not_exist(tmp_path):
    """Se o parquet nao existe ainda, upsert cria com os dados novos."""
    unified = tmp_path / "unified"
    # unified nao existe ainda

    new = pd.DataFrame([
        {"conversation_id": "c1", "source": "claude_code", "message_count": 5},
    ])

    from src.merge import upsert_unified
    upsert_unified(unified, {"conversations": new})

    result = pd.read_parquet(unified / "conversations.parquet")
    assert len(result) == 1
    assert result.iloc[0]["conversation_id"] == "c1"


def test_upsert_skips_empty_dataframes(tmp_path):
    """DataFrames vazios sao ignorados sem erro."""
    unified = tmp_path / "unified"
    unified.mkdir()

    pd.DataFrame([
        {"conversation_id": "c1", "source": "claude_code", "message_count": 5},
    ]).to_parquet(unified / "conversations.parquet")

    from src.merge import upsert_unified
    upsert_unified(unified, {"conversations": pd.DataFrame(), "messages": None})

    # Original intacto
    result = pd.read_parquet(unified / "conversations.parquet")
    assert len(result) == 1


def test_upsert_atomic_write_on_failure(tmp_path, monkeypatch):
    """Se falhar no rename, parquet original permanece integro (escrita atomica)."""
    unified = tmp_path / "unified"
    unified.mkdir()

    pd.DataFrame([
        {"conversation_id": "c1", "message_count": 5},
    ]).to_parquet(unified / "conversations.parquet")

    original_rename = Path.rename

    def fail_rename(self, target):
        if str(self).endswith(".tmp"):
            raise OSError("simulated disk full")
        return original_rename(self, target)

    monkeypatch.setattr(Path, "rename", fail_rename)

    new = pd.DataFrame([{"conversation_id": "c2", "message_count": 10}])

    from src.merge import upsert_unified
    with pytest.raises(OSError):
        upsert_unified(unified, {"conversations": new})

    # Original deve estar intacto
    result = pd.read_parquet(unified / "conversations.parquet")
    assert len(result) == 1
    assert result.iloc[0]["conversation_id"] == "c1"
