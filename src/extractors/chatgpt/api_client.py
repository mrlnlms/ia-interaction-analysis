"""HTTP client pras APIs internas do ChatGPT.

Usa playwright.async_api.APIRequestContext — cookies da sessao logada via
auth.py sao enviados automaticamente.
"""

import asyncio
import logging
from typing import Any

logger = logging.getLogger(__name__)

BASE_URL = "https://chatgpt.com/backend-api"

# Rate limit config (conservador, ajustar empiricamente)
RATE_LIMIT_WAIT_SECONDS = 30
MAX_RETRIES_429 = 3
BACKOFF_MULTIPLIER = 2


class ChatGPTAPIClient:
    """Client pras APIs internas do ChatGPT via Playwright request context."""

    def __init__(self, request_context):
        """
        Args:
            request_context: instancia de playwright.async_api.APIRequestContext
                             (geralmente vem de browser_context.request).
        """
        self._ctx = request_context

    async def _request_with_retry(
        self,
        method: str,
        url: str,
        *,
        json: Any = None,
        params: dict | None = None,
    ) -> dict | list:
        """Helper interno com retry em 429 + backoff.

        Raises:
            RuntimeError: se 401/403 (sessao expirou) — usuario deve re-login.
            RuntimeError: se 4xx persistente ou 5xx apos retries.
        """
        retries = 0
        wait_seconds = RATE_LIMIT_WAIT_SECONDS

        while True:
            if method == "GET":
                response = await self._ctx.get(url, params=params)
            elif method == "POST":
                # Playwright APIRequestContext.post aceita `data=` pra JSON body
                # (converte internamente). Se body for None, envia sem payload.
                # Importante: NAO e form-encoded, e JSON com Content-Type application/json.
                response = await self._ctx.post(url, data=json) if json is not None else await self._ctx.post(url)
            else:
                raise ValueError(f"Metodo HTTP nao suportado: {method}")

            # NOTA: `response.ok` e property em Playwright APIResponse (confirmado em Task 0.1).
            if response.ok:
                return await response.json()

            if response.status in (401, 403):
                raise RuntimeError(
                    "Sessao ChatGPT expirou. Rode 'python scripts/chatgpt-login.py'."
                )

            if response.status == 429:
                if retries >= MAX_RETRIES_429:
                    raise RuntimeError(
                        f"Rate limit persistente apos {MAX_RETRIES_429} retries em {url}"
                    )
                logger.warning(
                    f"429 em {url}, aguardando {wait_seconds}s (retry {retries+1}/{MAX_RETRIES_429})"
                )
                await asyncio.sleep(wait_seconds)
                retries += 1
                wait_seconds *= BACKOFF_MULTIPLIER
                continue

            raise RuntimeError(
                f"HTTP {response.status} em {method} {url}"
            )
