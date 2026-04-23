"""Orquestra descoberta completa de IDs de convs em todas as fontes.

Unifica: main + archived + shared + project conversations.
Dedupe no final por conversation_id.
"""

import asyncio
import logging

from src.extractors.chatgpt.api_client import ChatGPTAPIClient
from src.extractors.chatgpt.models import ConversationMeta

logger = logging.getLogger(__name__)

PAGE_SIZE = 100
PROJECT_PAGE_SLEEP_SECONDS = 0.5  # matches migrate.js rate limit


async def discover_all(client: ChatGPTAPIClient, page=None) -> list[ConversationMeta]:
    """Descoberta completa — todas as fontes + dedup.

    Args:
        client: ChatGPTAPIClient autenticado.
        page: opcional, playwright.Page pra DOM fallback de projects (nao usado no MVP).

    Returns:
        Lista deduplicada de ConversationMeta de todas as fontes.
    """
    by_id: dict[str, ConversationMeta] = {}

    # Main
    logger.info("Descobrindo convs principais (paginado)...")
    async for meta in _paginate(client.list_conversations):
        by_id[meta.id] = meta
    logger.info(f"  Main: {len(by_id)} convs")

    # Archived
    logger.info("Descobrindo convs arquivadas (paginado)...")
    count_before = len(by_id)
    async for meta in _paginate(client.list_archived):
        by_id[meta.id] = meta  # pode sobrescrever main (archived tem is_archived=true)
    logger.info(f"  Archived: +{len(by_id) - count_before} convs novas")

    # Shared
    logger.info("Descobrindo convs compartilhadas...")
    count_before = len(by_id)
    async for meta in _paginate(client.list_shared):
        by_id[meta.id] = meta
    logger.info(f"  Shared: +{len(by_id) - count_before} convs novas")

    # Projects — cursor-based pagination (formato confirmado pelo Task 0.1)
    logger.info("Descobrindo projetos + suas convs...")
    projects = await client.list_projects()
    count_before = len(by_id)
    for proj in projects:
        cursor: int | str | None = 0
        while True:
            page_metas, next_cursor = await client.list_project_conversations(
                proj.id, cursor=cursor
            )
            for meta in page_metas:
                by_id[meta.id] = meta
            if next_cursor is None or not page_metas:
                break
            cursor = next_cursor
            await asyncio.sleep(PROJECT_PAGE_SLEEP_SECONDS)
    logger.info(
        f"  Projects: {len(projects)} projetos, +{len(by_id) - count_before} convs novas"
    )

    return list(by_id.values())


async def _paginate(list_fn, page_size: int = PAGE_SIZE):
    """Generator assincrono que itera paginas ate esgotar.

    Para endpoints offset-based (list_conversations, list_archived, list_shared).
    """
    offset = 0
    while True:
        batch = await list_fn(offset=offset, limit=page_size)
        if not batch:
            return
        for meta in batch:
            yield meta
        if len(batch) < page_size:
            return
        offset += page_size
