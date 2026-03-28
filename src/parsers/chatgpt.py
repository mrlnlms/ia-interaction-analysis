"""Parser para dados exportados do ChatGPT (formato GPT2Claude Migration Kit)."""

import json
from pathlib import Path

import pandas as pd

from src.parsers.base import BaseParser
from src.schema.models import Conversation, Message


class ChatGPTParser(BaseParser):
    source_name = "chatgpt"

    def parse(self, input_path: Path) -> None:
        with open(input_path, encoding="utf-8") as f:
            raw = json.load(f)

        conversations = raw.get("conversations", [])

        for conv_data in conversations:
            raw_messages = conv_data.get("messages", [])
            if not raw_messages:
                continue

            messages, has_research = self._extract_messages(conv_data["id"], raw_messages)
            mode = "research" if has_research else "chat"

            self.conversations.append(Conversation(
                conversation_id=conv_data["id"],
                source=self.source_name,
                title=conv_data.get("title") or None,
                created_at=self._parse_ts(conv_data.get("create_time")),
                updated_at=self._parse_ts(conv_data.get("update_time")),
                message_count=len(messages),
                model=conv_data.get("model"),
                account=self.account,
                mode=mode,
                project=conv_data.get("project") or None,
            ))
            self.messages.extend(messages)

    def _extract_messages(self, conv_id: str, raw_messages: list[dict]) -> tuple[list[Message], bool]:
        messages = []
        has_research = False
        pending_tool = None
        seq = 0

        for raw_msg in raw_messages:
            role = raw_msg.get("role", "")

            if role == "tool":
                pending_tool = raw_msg.get("content", "")
                if raw_msg.get("model") == "research":
                    has_research = True
                continue

            if role not in ("user", "assistant"):
                continue

            seq += 1
            tool_results = None
            if role == "assistant" and pending_tool:
                tool_results = pending_tool
                pending_tool = None

            ts = raw_msg.get("timestamp")
            created_at = pd.Timestamp(ts, unit="s") if isinstance(ts, (int, float)) else self._ts(ts)

            messages.append(Message(
                message_id=f"{conv_id}_{seq}",
                conversation_id=conv_id,
                source=self.source_name,
                sequence=seq,
                role=role,
                content=raw_msg.get("content", ""),
                model=raw_msg.get("model") if role == "assistant" else None,
                created_at=created_at,
                account=self.account,
                content_types="text",
                tool_results=tool_results,
            ))

        return messages, has_research

    def _parse_ts(self, value) -> pd.Timestamp:
        if value is None:
            return pd.NaT
        if isinstance(value, (int, float)):
            return pd.Timestamp(value, unit="s")
        return self._ts(value)
