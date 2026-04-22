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


@pytest.fixture
def processed_with_dupes(tmp_path):
    """Parquets com duplicatas em conversations e messages."""
    processed = tmp_path / "processed"
    processed.mkdir()

    # Duas fontes com mesma conversation_id
    for prefix in ("source_a", "source_b"):
        convs = pd.DataFrame({
            "conversation_id": ["conv_1"],
            "source": ["claude_ai"],
            "title": ["Chat A"],
            "created_at": pd.to_datetime(["2026-01-01"]),
            "updated_at": pd.to_datetime(["2026-01-01"]),
            "message_count": [1],
            "model": [None],
        })
        convs.to_parquet(processed / f"{prefix}_conversations.parquet")

    # Messages com word_count ja computado + duplicata
    msgs = pd.DataFrame({
        "message_id": ["msg_1"],
        "conversation_id": ["conv_1"],
        "source": ["claude_ai"],
        "sequence": [1],
        "role": ["user"],
        "content": ["Hello world"],
        "model": [None],
        "created_at": pd.to_datetime(["2026-01-01"]),
        "word_count": [2],
    })
    msgs.to_parquet(processed / "source_a_messages.parquet")
    msgs.to_parquet(processed / "source_b_messages.parquet")

    return tmp_path


def test_merge_dedup_conversations(processed_with_dupes):
    unified = processed_with_dupes / "unified"
    merge_processed(processed_with_dupes / "processed", unified)
    df = pd.read_parquet(unified / "conversations.parquet")
    assert len(df) == 1


def test_merge_dedup_messages(processed_with_dupes):
    unified = processed_with_dupes / "unified"
    merge_processed(processed_with_dupes / "processed", unified)
    df = pd.read_parquet(unified / "messages.parquet")
    assert len(df) == 1


def test_merge_preserves_word_count(processed_with_dupes):
    unified = processed_with_dupes / "unified"
    merge_processed(processed_with_dupes / "processed", unified)
    df = pd.read_parquet(unified / "messages.parquet")
    assert df.iloc[0]["word_count"] == 2


def test_merge_no_files(tmp_path):
    processed = tmp_path / "processed"
    processed.mkdir()
    unified = tmp_path / "unified"
    merge_processed(processed, unified)
    assert not list(unified.glob("*.parquet"))


def test_merge_acumula_com_unified_existente(tmp_path):
    """Merge acumula dados novos com unified existente — nunca perde dados antigos."""
    processed = tmp_path / "processed"
    processed.mkdir()
    unified = tmp_path / "unified"
    unified.mkdir()

    # Rodada 1: claude_ai
    pd.DataFrame({
        "conversation_id": ["claude_1"],
        "source": ["claude_ai"],
        "title": ["Chat A"],
        "created_at": pd.to_datetime(["2026-01-01"]),
        "updated_at": pd.to_datetime(["2026-01-01"]),
        "message_count": [3],
        "model": [None],
    }).to_parquet(processed / "claude_ai_conversations.parquet")

    merge_processed(processed, unified)
    assert len(pd.read_parquet(unified / "conversations.parquet")) == 1

    # Rodada 2: limpar processed (simula deletar raw antigo), adicionar so chatgpt
    for f in processed.glob("*.parquet"):
        f.unlink()

    pd.DataFrame({
        "conversation_id": ["gpt_1"],
        "source": ["chatgpt"],
        "title": ["Chat B"],
        "created_at": pd.to_datetime(["2026-01-02"]),
        "updated_at": pd.to_datetime(["2026-01-02"]),
        "message_count": [5],
        "model": [None],
    }).to_parquet(processed / "chatgpt_conversations.parquet")

    merge_processed(processed, unified)

    # Deve ter os dois — claude_1 do unified anterior + gpt_1 do novo
    df = pd.read_parquet(unified / "conversations.parquet")
    assert len(df) == 2
    assert set(df["conversation_id"]) == {"claude_1", "gpt_1"}


def test_merge_acumulativo_dedup(tmp_path):
    """Re-processar mesmos dados nao duplica no unified."""
    processed = tmp_path / "processed"
    processed.mkdir()
    unified = tmp_path / "unified"

    convs = pd.DataFrame({
        "conversation_id": ["conv_1"],
        "source": ["claude_ai"],
        "title": ["Chat A"],
        "created_at": pd.to_datetime(["2026-01-01"]),
        "updated_at": pd.to_datetime(["2026-01-01"]),
        "message_count": [3],
        "model": [None],
    })
    convs.to_parquet(processed / "claude_ai_conversations.parquet")

    # Rodar 2x com mesmos dados
    merge_processed(processed, unified)
    merge_processed(processed, unified)

    df = pd.read_parquet(unified / "conversations.parquet")
    assert len(df) == 1  # dedup, nao duplicou


def test_merge_processed_novo_ganha_sobre_unified_antigo(tmp_path):
    """Fix de parser: quando processed tem mesma conversation_id do unified existente,
    a versao NOVA (processed) deve prevalecer. Caso contrario, fix de parser nao propaga."""
    processed = tmp_path / "processed"
    processed.mkdir()
    unified = tmp_path / "unified"

    # Rodada 1: dado com titulo ANTIGO
    pd.DataFrame({
        "conversation_id": ["conv_1"],
        "source": ["claude_ai"],
        "title": ["Titulo ANTIGO"],
        "created_at": pd.to_datetime(["2026-01-01"]),
        "updated_at": pd.to_datetime(["2026-01-01"]),
        "message_count": [3],
        "model": [None],
    }).to_parquet(processed / "claude_ai_conversations.parquet")

    merge_processed(processed, unified)

    # Rodada 2: mesmo conversation_id, titulo NOVO (simula fix de parser)
    pd.DataFrame({
        "conversation_id": ["conv_1"],
        "source": ["claude_ai"],
        "title": ["Titulo NOVO"],
        "created_at": pd.to_datetime(["2026-01-01"]),
        "updated_at": pd.to_datetime(["2026-01-01"]),
        "message_count": [3],
        "model": [None],
    }).to_parquet(processed / "claude_ai_conversations.parquet")

    merge_processed(processed, unified)

    df = pd.read_parquet(unified / "conversations.parquet")
    assert len(df) == 1
    assert df.iloc[0]["title"] == "Titulo NOVO", \
        "Processed novo deve ganhar sobre unified antigo (keep='last')"
