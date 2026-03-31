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


def _get_candidate_messages(
    unified_dir: Path, offset_hours: int = 0, messages: pd.DataFrame | None = None
) -> pd.DataFrame:
    """Filtra mensagens candidatas: role=user, >20 chars, human_ai."""
    if messages is None:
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


def _make_episode_id(content: str, day) -> str:
    """Gera episode_id deterministico via sha256."""
    raw = f"{content}|{day}"
    return hashlib.sha256(raw.encode()).hexdigest()[:16]


def _cluster_into_episodes(matches: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Agrupa matches em episodios por similaridade de conteudo dentro do dia."""
    episodes = []
    episode_msg_rows = []

    for day, group in matches.groupby("day"):
        seen = []

        for _, row in group.iterrows():
            content = row["content_a"]
            pair = {"msg_id_a": row["msg_id_a"], "msg_id_b": row["msg_id_b"], "score": row["pair_score"]}
            found = False

            for ep in seen:
                if fuzz.ratio(
                    content[:CONTENT_CLUSTER_LEN],
                    ep["content"][:CONTENT_CLUSTER_LEN],
                ) >= CLUSTER_THRESHOLD:
                    ep["sources"].add(row["source_a"])
                    ep["sources"].add(row["source_b"])
                    ep["message_ids"].add(row["msg_id_a"])
                    ep["message_ids"].add(row["msg_id_b"])
                    ep["pairs"].append(pair)
                    ep["scores"].append(row["pair_score"])
                    found = True
                    break

            if not found:
                seen.append({
                    "day": day,
                    "content": content,
                    "sources": {row["source_a"], row["source_b"]},
                    "message_ids": {row["msg_id_a"], row["msg_id_b"]},
                    "pairs": [pair],
                    "scores": [row["pair_score"]],
                })

        for ep in seen:
            eid = _make_episode_id(ep["content"], ep["day"])
            episodes.append({
                "episode_id": eid,
                "platforms": ",".join(sorted(ep["sources"])),
                "avg_score": round(sum(ep["scores"]) / len(ep["scores"]), 1),
                "date": ep["day"],
                "message_count": len(ep["message_ids"]),
                "content_preview": ep["content"][:CONTENT_PREVIEW_LEN],
            })
            for pair in ep["pairs"]:
                episode_msg_rows.append({
                    "episode_id": eid,
                    "msg_id_a": pair["msg_id_a"],
                    "msg_id_b": pair["msg_id_b"],
                    "pair_score": pair["score"],
                })

    episodes_df = pd.DataFrame(episodes)
    episode_messages_df = pd.DataFrame(episode_msg_rows)

    return episodes_df, episode_messages_df


def compute_episodes(
    unified_dir: Path, offset_hours: int = 0
) -> dict[str, pd.DataFrame]:
    """Calcula episodios de comparative prompting.

    Returns dict com 3 DataFrames: episodes, episode_messages, messages_enriched.
    """
    messages = pd.read_parquet(unified_dir / "messages.parquet")
    candidates = _get_candidate_messages(unified_dir, offset_hours, messages=messages)
    matches = _find_matches(candidates)

    if matches.empty:
        messages["episode_id"] = None
        return {
            "episodes": pd.DataFrame(columns=[
                "episode_id", "platforms", "avg_score", "date",
                "message_count", "content_preview",
            ]),
            "episode_messages": pd.DataFrame(columns=[
                "episode_id", "msg_id_a", "msg_id_b", "pair_score",
            ]),
            "messages_enriched": messages,
        }

    episodes, episode_messages = _cluster_into_episodes(matches)

    # Denormalizar episode_id nas messages
    if "episode_id" in messages.columns:
        messages = messages.drop(columns=["episode_id"])

    ids_a = episode_messages[["episode_id", "msg_id_a"]].rename(columns={"msg_id_a": "message_id"})
    ids_b = episode_messages[["episode_id", "msg_id_b"]].rename(columns={"msg_id_b": "message_id"})
    msg_episode_map = pd.concat([ids_a, ids_b]).drop_duplicates(subset=["message_id"])
    messages = messages.merge(msg_episode_map, on="message_id", how="left")

    return {
        "episodes": episodes,
        "episode_messages": episode_messages,
        "messages_enriched": messages,
    }
