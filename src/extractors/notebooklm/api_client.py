"""Client NotebookLM — wraps batchexecute com metodos semanticos.

Os payloads dos rpcids foram observados empiricamente. Se algo quebrar,
investigar no DevTools e ajustar.
"""

from playwright.async_api import BrowserContext

from src.extractors.notebooklm.batchexecute import call_rpc


RPC_LIST_NOTEBOOKS = "wXbhsf"       # "My Notebooks" — payload [null,1,null,[2]]
RPC_LIST_FEATURED = "ub2Bae"        # Featured/Explore (sample notebooks) — payload [[2]]
RPC_METADATA = "rLM1Ne"              # metadata basica + sources list
RPC_GUIDE = "VfAZjd"                 # guide (summary + questoes)
RPC_CHAT = "khqZz"                   # chat history
RPC_NOTES = "cFji9"                  # notes + briefs
RPC_AUDIOS = "gArtLc"                # audio overviews + URLs
RPC_SOURCE_CONTENT = "hizoJc"        # source content extraido
RPC_MIND_MAP = "hPTbtc"              # mind map UUID


class NotebookLMClient:
    def __init__(self, context: BrowserContext, session: dict, hl: str = "en"):
        """hl: 'en' pra conta hello, 'pt-BR' pra marloon (afeta labels de metadata)."""
        self.context = context
        self.session = session
        self.hl = hl
        self._reqid = 0

    def _next_reqid(self) -> int:
        self._reqid += 1
        return self._reqid

    async def _call(self, rpcid: str, payload, source_path: str | None = None):
        return await call_rpc(
            self.context, self.session, rpcid, payload,
            reqid=self._next_reqid(), source_path=source_path, hl=self.hl,
        )

    # --- Discovery ---

    async def list_notebooks(self) -> list[dict]:
        """Lista 'My Notebooks' via wXbhsf. Payload [null,1,null,[2]] = todos.

        Extrai timestamps de nb[5][5] (update) e nb[5][8] (create) — formato
        [epoch_seconds, nanos]. Sao usados pelo reconciler pra decidir refetch.
        """
        data = await self._call(RPC_LIST_NOTEBOOKS, [None, 1, None, [2]])
        if not data or not isinstance(data, list):
            return []
        notebooks = data[0] if isinstance(data[0], list) else []
        parsed = []
        for nb in notebooks:
            if not isinstance(nb, list) or len(nb) < 3:
                continue
            title = nb[0] if isinstance(nb[0], str) else ""
            uuid = nb[2] if len(nb) > 2 and isinstance(nb[2], str) else None
            if not uuid:
                continue
            # Timestamps em nb[5] — lista de atributos do notebook
            update_time = None
            create_time = None
            if len(nb) > 5 and isinstance(nb[5], list):
                attrs = nb[5]
                if len(attrs) > 5 and isinstance(attrs[5], list) and len(attrs[5]) >= 1:
                    update_time = attrs[5][0]  # epoch seconds
                if len(attrs) > 8 and isinstance(attrs[8], list) and len(attrs[8]) >= 1:
                    create_time = attrs[8][0]
            parsed.append({
                "uuid": uuid,
                "title": title,
                "emoji": nb[3] if len(nb) > 3 and isinstance(nb[3], str) else "",
                "update_time": update_time,
                "create_time": create_time,
                "raw": nb,
            })
        return parsed

    # --- Per-notebook fetches ---

    async def fetch_metadata(self, notebook_uuid: str) -> dict | None:
        """rLM1Ne — metadata + sources list."""
        return await self._call(
            RPC_METADATA, [notebook_uuid, None, [2], None, 0],
            source_path=f"/notebook/{notebook_uuid}",
        )

    async def fetch_guide(self, notebook_uuid: str) -> dict | None:
        """VfAZjd — guide (summary + sugestao de perguntas)."""
        return await self._call(
            RPC_GUIDE, [notebook_uuid, [2]],
            source_path=f"/notebook/{notebook_uuid}",
        )

    async def fetch_chat(self, notebook_uuid: str) -> dict | None:
        """khqZz — chat history."""
        return await self._call(
            RPC_CHAT, [notebook_uuid, None, None, [2]],
            source_path=f"/notebook/{notebook_uuid}",
        )

    async def fetch_notes(self, notebook_uuid: str) -> dict | None:
        """cFji9 — notes + briefs."""
        return await self._call(
            RPC_NOTES, [notebook_uuid, None, None, [2]],
            source_path=f"/notebook/{notebook_uuid}",
        )

    async def fetch_audios(self, notebook_uuid: str) -> dict | None:
        """gArtLc — audio overviews. Payload verbatim capturado do browser."""
        payload = [
            [2, None, None,
             [1, None, None, None, None, None, None, None, None, None, [1]],
             [[1, 4, 2, 3, 6]]],
            notebook_uuid,
            'NOT artifact.status = "ARTIFACT_STATUS_SUGGESTED"',
        ]
        return await self._call(
            RPC_AUDIOS, payload,
            source_path=f"/notebook/{notebook_uuid}",
        )

    async def fetch_mind_map(self, notebook_uuid: str) -> dict | None:
        """hPTbtc — retorna UUID do mind map se existir."""
        return await self._call(
            RPC_MIND_MAP, [[], None, notebook_uuid, 20],
            source_path=f"/notebook/{notebook_uuid}",
        )

    async def fetch_source_content(self, notebook_uuid: str, source_uuid: str) -> dict | None:
        """hizoJc — source content (texto extraido + URLs de paginas renderizadas).

        Retorna o payload bruto. Parse da estrutura fica em asset_downloader/fetcher.
        """
        return await self._call(
            RPC_SOURCE_CONTENT, [[source_uuid], [2], [2]],
            source_path=f"/notebook/{notebook_uuid}",
        )

    # --- Asset download ---

    async def download_asset(self, url: str, timeout_ms: int = 120000) -> bytes | None:
        """Baixa binario (audio/page image) via fetch direto. Usa cookies do context.

        URLs do tipo lh3.googleusercontent.com/notebooklm/{token} redirecionam 2x
        ate chegar em googlevideo.com/videoplayback (audio) ou conteudo final.
        Timeout 120s pra audios grandes.
        """
        clean = url.replace("\\u003d", "=").replace("\\u0026", "&")
        resp = await self.context.request.get(clean, timeout=timeout_ms)
        if not resp.ok:
            return None
        return await resp.body()
