"""Enrichment: episode_id — deteccao de comparative prompting cross-plataforma."""

import hashlib
from itertools import combinations
from pathlib import Path

import pandas as pd
from rapidfuzz import fuzz

SIMILARITY_THRESHOLD = 70
CLUSTER_THRESHOLD = 80
CONTENT_COMPARE_LEN = 500
CONTENT_CLUSTER_LEN = 200
CONTENT_PREVIEW_LEN = 100
MIN_CONTENT_LEN = 20


def _get_candidate_messages(unified_dir: Path, offset_hours: int = 0) -> pd.DataFrame:
    """Filtra mensagens candidatas: role=user, >20 chars, human_ai."""
    messages = pd.read_parquet(unified_dir / "messages.parquet")
    conversations = pd.read_parquet(unified_dir / "conversations.parquet")

    human_convs = set(
        conversations.loc[
            conversations["interaction_type"] == "human_ai", "conversation_id"
        ]
    )

    candidates = messages[
        (messages["role"] == "user")
        & (messages["content"].notna())
        & (messages["content"].str.len() > MIN_CONTENT_LEN)
        & (messages["created_at"].notna())
        & (messages["conversation_id"].isin(human_convs))
    ].copy()

    candidates["day"] = (
        candidates["created_at"] - pd.Timedelta(hours=offset_hours)
    ).dt.date

    return candidates[["message_id", "conversation_id", "source", "content", "created_at", "day"]]
