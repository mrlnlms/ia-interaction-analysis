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


def _find_matches(candidates: pd.DataFrame) -> pd.DataFrame:
    """Encontra pares cross-plataforma com similaridade >= threshold."""
    matches = []

    for day, day_msgs in candidates.groupby("day"):
        sources = day_msgs["source"].unique()
        if len(sources) < 2:
            continue

        for src_a, src_b in combinations(sorted(sources), 2):
            msgs_a = day_msgs[day_msgs["source"] == src_a]
            msgs_b = day_msgs[day_msgs["source"] == src_b]

            for _, ma in msgs_a.iterrows():
                for _, mb in msgs_b.iterrows():
                    score = fuzz.ratio(
                        ma["content"][:CONTENT_COMPARE_LEN],
                        mb["content"][:CONTENT_COMPARE_LEN],
                    )
                    if score >= SIMILARITY_THRESHOLD:
                        matches.append({
                            "day": day,
                            "source_a": src_a,
                            "source_b": src_b,
                            "pair_score": score,
                            "msg_id_a": ma["message_id"],
                            "msg_id_b": mb["message_id"],
                            "content_a": ma["content"],
                            "content_b": mb["content"],
                        })

    if not matches:
        return pd.DataFrame(columns=[
            "day", "source_a", "source_b", "pair_score",
            "msg_id_a", "msg_id_b", "content_a", "content_b",
        ])

    return pd.DataFrame(matches)
