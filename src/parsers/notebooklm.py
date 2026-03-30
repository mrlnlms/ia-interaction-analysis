"""Parser para metadados de notebooks do NotebookLM (scrapeados em markdown).

Suporta duas fontes:
- Inventarios markdown (parse): titulo, datas, sources, UUID
- Downloads Playwright (parse_downloads): chat, notes, guide, audio metadata
"""

import json
import re
from pathlib import Path

import pandas as pd

from src.parsers.base import BaseParser
from src.schema.models import Conversation, Message

# Meses em portugues abreviado
_PT_MONTHS = {
    "jan.": 1, "fev.": 2, "mar.": 3, "abr.": 4,
    "mai.": 5, "jun.": 6, "jul.": 7, "ago.": 8,
    "set.": 9, "out.": 10, "nov.": 11, "dez.": 12,
}

_UUID_RE = re.compile(r"/notebook/([0-9a-f-]{36})")


class NotebookLMParser(BaseParser):
    source_name = "notebooklm"

    def parse(self, input_path: Path) -> None:
        text = input_path.read_text(encoding="utf-8")

        for line in text.splitlines():
            line = line.strip()
            if not line.startswith("|"):
                continue
            cells = [c.strip() for c in line.split("|")]
            # Remove empty strings from split
            cells = [c for c in cells if c]

            # Skip header and separator rows
            if not cells or cells[0] == "#" or cells[0].startswith("-"):
                continue

            # First cell should be a number
            try:
                int(cells[0])
            except ValueError:
                continue

            uuid = self._extract_uuid(cells)
            if not uuid:
                continue

            if len(cells) >= 7:
                conv = self._parse_7col(cells, uuid)
            elif len(cells) >= 5:
                conv = self._parse_5col(cells, uuid)
            else:
                continue

            if conv:
                self.conversations.append(conv)

    def _extract_uuid(self, cells: list[str]) -> str | None:
        for cell in cells:
            m = _UUID_RE.search(cell)
            if m:
                return m.group(1)
        return None

    def _parse_7col(self, cells: list[str], uuid: str) -> Conversation:
        """Parse: # | Titulo | Criado | Atualizado | Sources | Fontes | Link"""
        title = cells[1]
        created_at = pd.Timestamp(cells[2])
        updated_at = pd.Timestamp(cells[3])

        return Conversation(
            conversation_id=uuid,
            source=self.source_name,
            title=title,
            created_at=created_at,
            updated_at=updated_at,
            message_count=0,
            model=None,
            account=self.account,
            url=f"https://notebooklm.google.com/notebook/{uuid}",
        )

    def _parse_5col(self, cells: list[str], uuid: str) -> Conversation:
        """Parse: # | Titulo | Data | Sources | Link"""
        title = cells[1]
        created_at = self._parse_pt_date(cells[2])

        return Conversation(
            conversation_id=uuid,
            source=self.source_name,
            title=title,
            created_at=created_at,
            updated_at=created_at,
            message_count=0,
            model=None,
            account=self.account,
            url=f"https://notebooklm.google.com/notebook/{uuid}",
        )

    def parse_downloads(self, downloads_dir: Path) -> None:
        """Le chat.json dos notebooks baixados e cria Messages.

        Tambem atualiza message_count das Conversations existentes.
        downloads_dir deve ser a pasta da conta (ex: data/raw/NotebookLM Data/more.design/).
        """
        existing_convs = {c.conversation_id: c for c in self.conversations}

        for chat_file in downloads_dir.glob("*/chat.json"):
            uuid = chat_file.parent.name
            chat = json.loads(chat_file.read_text(encoding="utf-8"))
            if not chat:
                continue

            messages = []
            for seq, msg in enumerate(chat, 1):
                ts = pd.Timestamp(msg["timestamp"]) if msg.get("timestamp") else pd.NaT
                messages.append(Message(
                    message_id=msg.get("id", f"{uuid}_{seq}"),
                    conversation_id=uuid,
                    source=self.source_name,
                    sequence=seq,
                    role=msg["role"],
                    content=msg.get("content", ""),
                    model=None,
                    created_at=ts,
                    account=self.account,
                    content_types="text",
                ))

            self.messages.extend(messages)

            # Atualizar message_count se a conversa ja existe
            if uuid in existing_convs:
                existing_convs[uuid].message_count = len(messages)

    def _parse_pt_date(self, text: str) -> pd.Timestamp:
        """Parse '25 de mai. de 2025' → Timestamp."""
        parts = text.strip().split()
        # Expected: ['25', 'de', 'mai.', 'de', '2025']
        if len(parts) >= 5:
            day = int(parts[0])
            month = _PT_MONTHS.get(parts[2], 1)
            year = int(parts[4])
            return pd.Timestamp(year=year, month=month, day=day)
        # Fallback: try direct parse
        return pd.Timestamp(text)
