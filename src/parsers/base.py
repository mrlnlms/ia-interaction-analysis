# src/parsers/base.py
"""Interface base para parsers de cada fonte de AI."""

import logging
from abc import ABC, abstractmethod
from pathlib import Path

import pandas as pd

logger = logging.getLogger(__name__)

from src.schema.models import (
    Conversation,
    Message,
    ClaudeCodeEvent,
    conversations_to_df,
    messages_to_df,
    claude_code_events_to_df,
)


class BaseParser(ABC):
    """Classe base que todo parser de fonte deve estender.

    Subclasses implementam parse() para popular self.conversations,
    self.messages e opcionalmente self.events.
    """

    source_name: str = ""

    def __init__(self, account: str | None = None):
        self.account = account
        self.reset()

    def reset(self):
        self.conversations: list[Conversation] = []
        self.messages: list[Message] = []
        self.events: list[ClaudeCodeEvent] = []

    @abstractmethod
    def parse(self, input_path: Path) -> None:
        """Le o arquivo/diretorio de input e popula conversations e messages."""
        ...

    def conversations_df(self) -> pd.DataFrame:
        return conversations_to_df(self.conversations)

    def messages_df(self) -> pd.DataFrame:
        return messages_to_df(self.messages)

    def events_df(self) -> pd.DataFrame:
        return claude_code_events_to_df(self.events)

    def save(self, output_dir: Path) -> None:
        """Salva DataFrames como parquet no diretorio de output."""
        output_dir.mkdir(parents=True, exist_ok=True)

        conv_df = self.conversations_df()
        if not conv_df.empty:
            conv_df.to_parquet(output_dir / f"{self.source_name}_conversations.parquet")

        msg_df = self.messages_df()
        if not msg_df.empty:
            msg_df["word_count"] = msg_df["content"].fillna("").str.split().str.len()
            msg_df.to_parquet(output_dir / f"{self.source_name}_messages.parquet")

        evt_df = self.events_df()
        if not evt_df.empty:
            evt_df.to_parquet(output_dir / f"{self.source_name}_events.parquet")

    @staticmethod
    def _ts(value) -> pd.Timestamp:
        """Helper para criar Timestamp a partir de string. Retorna NaT se None."""
        if value is None:
            return pd.NaT
        return pd.Timestamp(value)
