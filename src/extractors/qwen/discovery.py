"""Discovery: lista chats + projects, salva discovery_ids.json + projects.json."""

import json
from pathlib import Path

from src.extractors.qwen.api_client import QwenAPIClient


async def discover(client: QwenAPIClient, output_dir: Path) -> list[dict]:
    print("Descobrindo chats...")
    chats = await client.list_all_chats()
    print(f"  {len(chats)} chats")

    print("Listando projects...")
    projects = await client.list_projects()
    print(f"  {len(projects)} projects")

    output_dir.mkdir(parents=True, exist_ok=True)
    summary = [
        {
            "id": c["id"],
            "title": c.get("title") or "",
            "updated_at": c.get("updated_at"),
            "created_at": c.get("created_at"),
            "pinned": c.get("pinned", False),
            "chat_type": c.get("chat_type"),
            "project_id": c.get("project_id") or None,
        }
        for c in chats
    ]
    with open(output_dir / "discovery_ids.json", "w", encoding="utf-8") as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)
    with open(output_dir / "projects.json", "w", encoding="utf-8") as f:
        json.dump(projects, f, ensure_ascii=False, indent=2)
    return chats
