# Extractor findings — recovered from analysis project memory

Conteúdo originalmente em memories de Claude Code do projeto análise (`~/.claude/projects/-Users-mosx-Desktop-AI-Interaction-Analysis/memory/`).
Movido para este buffer em 2026-05-04 durante cleanup pós-migração — são findings de captura/discovery que valem pro projeto irmão (extractor).

**Como usar:** levar pra `docs/research/extractor-findings.md` no projeto irmão quando conveniente, ou desmembrar em arquivos por plataforma.

---

# project_chatgpt_shared_id_bug.md

---
name: ChatGPT /shared_conversations tem dois IDs — usar conversation_id, nao id
description: Bug arquitetural da discovery do ChatGPT fixado em 23/abr/2026 — items de shared retornam share_id no campo id e conversation_id separado. Usar id da 404 na fetch
type: project
originSessionId: b988c5a9-3d16-4e9d-8e8e-4ae9382a745a
---

Fato: o endpoint `/backend-api/shared_conversations` retorna items com dois IDs distintos:
- `id`: **share_id** (UUID do link publico, formato `https://chatgpt.com/share/{id}`)
- `conversation_id`: ID da conv real, bate com `/conversations` main/archived/projects

Usar `id` em `/backend-api/conversation/{id}` retorna HTTP 404 `conversation_not_found` — share lives em storage separado.

**Why:** esse bug estava mascarando 14 "conversas nao-fetched" (1.2%) na captura de 23/abr/2026. Investigacao mostrou que os 14 eram duplicatas logicas: share_ids cujas convs reais ja estavam nos 1161 fetched. Fix em `src/extractors/chatgpt/api_client.py` via helper `_meta_from_shared_item` que prefere `conversation_id`. Discovery pos-fix caiu de 1175 pra 1161, 100% interseccao com fetched.

**How to apply:**
- Ao adicionar novos endpoints que retornam items de shares/links publicos, **checar se tem `conversation_id` separado do `id`** antes de usar `id` como chave de dedup/fetch
- Padrao pode se repetir em outras fontes (Claude.ai share, Gemini share, etc). Ao escrever extractor novo, inspecionar a resposta crua de qualquer endpoint `*shared*` ou `*public*` antes de assumir `id` == conversation identifier
- Scripts one-off pra inspecionar resposta crua de endpoints: `/tmp/probe_shared_raw.py`, `/tmp/verify_shared_bug.py` (podem virar reference se o padrao aparecer de novo)
- `discovery_ids.json` agora e salvo no output de toda captura — permite diff entre discovery e fetched pra pegar falhas futuras sem re-rodar

---

# project_chatgpt_voice_not_bug.md

---
name: ChatGPT voice mode — API retorna transcript, parser ignora
description: Correção da memory anterior — audio_transcription vem no raw via dicts em parts. Parser atual ignora (trata parts como strings). Fase 0 DOM scrape virou opcional
type: project
originSessionId: b988c5a9-3d16-4e9d-8e8e-4ae9382a745a
---

**CORREÇÃO em 2026-04-23:** a memory anterior afirmava "voice mode do ChatGPT não tem transcript em nenhum export". Isso estava **errado** — refletia limitação do parser atual, não do export.

**Realidade confirmada via captura Python (`src/extractors/chatgpt/`) em 23/abr/2026:**

API single/batch do ChatGPT (`/backend-api/conversation/{id}`) **retorna audio_transcription completo** — user + assistant — via dicts em `message.content.parts`:

```json
{
  "content_type": "multimodal_text",
  "parts": [
    {"content_type": "real_time_user_audio_video_asset_pointer", "audio_asset_pointer": {...}},
    {"content_type": "audio_transcription", "direction": "in",
     "text": "Oi, boa noite. Eu queria que você assumisse o papel de psicoterapeuta."}
  ]
}
```

`direction: "in"` = user; `direction: "out"` = assistant.

**Dataset atual (`data/raw/ChatGPT Data 2026-04-23/chatgpt_raw.json`):**
- 131 audio_transcription parts em 9 convs
- Bate com inventário: 6 full_voice + 3 mostly_voice

**Por que o parser atual não via:** `src/parsers/chatgpt.py` itera `parts` assumindo strings. Ignora dicts. `audio_transcription` nunca entrou no banco.

**Implicações:**
- Conv `67be9dbe` (Psicoterapeuta virtual) — marcada como "pendente" na memory antiga — **tem transcript completo no raw**. Não precisa transcrição manual.
- Transcrições manuais em `data/curated/chatgpt_voice_manual_content.md` viram validação (comparar API vs manual), não fonte primária.
- Voice pass DOM scrape (código em `dom_voice.py`, Fase 0 manual) ficou **redundante** — dado já está na API. Mantém como fallback teórico.

**How to apply:**
- Parser rewrite (fora do escopo do plan 2026-04-23) deve detectar `part["content_type"] == "audio_transcription"` e usar `part["text"]`.
- Se usuário perguntar sobre conteúdo de uma conv voice, checar raw novo antes de apontar pra manual content.
- Nb 17 (`chatgpt_voice_candidates.parquet`) — a contagem via placeholders ainda vale como heurística pra identificar candidatos, mas o conteúdo já existe.

---

# project_chatgpt_assets_endpoint.md

---
name: ChatGPT assets — /backend-api/files/download/{id} retorna presigned URL
description: Endpoint descoberto via probe DevTools 23/abr/2026. GET retorna {download_url} presigned com ts+sig. Funciona pros dois formatos (sediment:// e file-service://). Base do asset_downloader. Taxa 547/555 (98.6%), 8 irrecuperáveis confirmados via UI (deleção server-side)
type: project
originSessionId: f0f4d75e-1054-480c-a559-24c1b9059cf2
---

Endpoint pra download de imagens e anexos de conversas ChatGPT:

```
GET /backend-api/files/download/{file_id}
  → {status: "success", download_url: "https://chatgpt.com/backend-api/estuary/content?id=X&ts=Y&sig=Z&p=fs&cid=1&v=0",
     file_name, creation_time, no_auth_user_upload, mime_type, ...}
```

Funciona pra **ambos formatos** de `asset_pointer` achados no raw:
- `sediment://file_XXX` (hex, moderno, 2024-2026)
- `file-service://file-XXX` (hífen, legado, 2023-2024)

O `download_url` retornado é presigned com `ts` + `sig` — faz um segundo GET nele com Bearer auth e retorna os bytes.

**Why:** antes desse achado, perdi ~2h tentando approach Playwright (abrir conv, scrollar, interceptar `<img>` tags). Approach funcionava parcial (~54%) mas:
- Falhava em convs grandes (virtualização React recicla elementos antes da captura)
- Falhava em convs cuja UI não renderiza mais `file-service://` bem
- Lento (~45s por conv × 105 = ~70min)

A API direta resolve: 1 request pra pegar URL + 1 pra baixar = ~0.5s por asset. Taxa final 98.4% (546/555), ~5min total.

**Descoberta via DevTools:** inspeção Network na conv Sicredi (`67ed179a-978c-800c-86da-d05ed42ee980`) revelou 95 requests pro endpoint `/backend-api/files/download/{file-XXX}`. Antes eu tinha tentado `/backend-api/files/{id}/download` (ordem invertida do path) — retornava `permission_error`. Diferença crítica.

**Anti-bug passado:** não confundir com `/backend-api/files/{id}/download` (permission_error em tudo). Endpoint correto tem `/download/` ANTES do id.

**Limitacoes conhecidas (8 irrecuperaveis confirmados via UI):**
1. **PDF multi-page (6 assets)**: `sediment://{hash}#{file_id}#p_{N}.jpg` sao paginas renderizadas. Parent file_id retorna "File not found" no /files/download/{id}. UI do ChatGPT ao abrir o anexo do PDF mostra "This file is no longer available" — deletado server-side.
2. **DALL-E expired (1 asset)**: `file_0000000026a451f6a660965cef5943d7` em conv "chat principal" (role=tool, 1536x1024). Retorna no_download_url. UI nao carrega a conv ("Unable to load conversation"). Provavel delecao/corrupcao server-side.
3. **Screenshot expired (1 asset)**: `file-EKz0Rp0rhRYCndomB1QVMbmL` em conv "Database Schema Overview" (role=user, 1157x1513). UI renderiza como spinner perpetuo. no_download_url via API.
4. **ETIMEDOUT transientes**: podem acontecer, retry geralmente resolve.

**How to apply:**
- Pra baixar todos assets após captura: `python scripts/chatgpt-download-assets.py "data/raw/ChatGPT Data <date>"`
- Output: `data/raw/ChatGPT Data <date>/assets/images/{conv_id}/{file_id}__{filename}.{ext}`
- Report em `assets/asset_download_report.json`
- Pra outros extractors (Claude.ai, Gemini): provavelmente padrão similar existe. Procurar endpoints com `/download/` antes do id.

**Arquitetura (src/extractors/chatgpt/asset_downloader.py):**
- `collect_image_assets_from_raw(raw_path)` — varre raw, extrai todos file_ids
- `fetch_download_url(ctx, token, file_id)` — GET /files/download/{id}
- `download_one_asset(ctx, token, file_id, out_dir)` — fluxo completo (URL + bytes + save)
- `run_asset_download(raw_dir, only_conv_ids=None)` — orquestrador
- Playwright usado APENAS pra obter token de sessão via `/api/auth/session`, não renderiza páginas

---

# project_chatgpt_project_sources.md

---
name: ChatGPT project sources — endpoint descoberto e capturado
description: Knowledge files de projects ChatGPT agora baixáveis via endpoint com ?gizmo_id param. Entregue 24/abr/2026
type: project
originSessionId: 046d1af5-d4a4-4965-933a-8bec35e69c87
---
# ChatGPT project sources — capturados em 24/abr/2026

## O problema original

Extractor ChatGPT descobria projects via `list_projects` (5-method cascade) e capturava `_project_id`/`_project_name` nas convs, mas **não baixava** os knowledge files que ficam no nível do project (sources/arquivos uploaded que aplicam a todas convs daquele project). Análogo aos `docs[]` dos projects do Claude.ai. Todas as convs viravam texto, mas os anexos de project eram invisíveis.

## Endpoint descoberto

```
# 1) Lista files de um project
GET /backend-api/gizmos/{project_id}
→ response tem campo top-level `files: [...]` (junto com `gizmo`, `tools`, `product_features`)
  Schema do file: {id, file_id, name, type (MIME), size, created_at}

# 2) Presigned URL pra download
GET /backend-api/files/download/{file_id}?gizmo_id={project_id}
→ {"status": "success", "download_url": "/backend-api/estuary/content?..."}

# SEM o ?gizmo_id:
→ {"status": "error", "error_code": "permission_error", "error_type": "GetDownloadLinkError"}
```

**Detalhe crítico:** o query param `?gizmo_id={project_id}` é obrigatório. Sem ele o server bloqueia com permission_error (mesmo com Bearer token válido). Com ele, libera a URL presigned que expira em ~horas.

## Resultado empírico (captura 24/abr/2026)

Rodado sobre `data/raw/ChatGPT Data 2026-04-23T12-40/` (47 project_ids dos 1.161 convs):

- **17/47 projects têm files** (30/47 vazios — projects criados sem knowledge base)
- **93 files baixados, 0 erros**
- **64.3MB** total

Top projects (por tamanho):
- Teste de Conceito: 12 files, 33.28MB
- DESIGN ETHICS: 5 files, 19.36MB
- My Project: 15 files, 8.67MB
- Transcript-Analyzer: 19 files, 2.11MB

Distribuição de tipos:
- 40 markdown (text/markdown)
- 16 Python (text/x-script.python)
- 14 PDF (application/pdf)
- 12 video (video/mp2t — TypeScript video files, possivelmente transcripts)
- 5 PNG, 3 CSV, 2 CSS, 1 EPUB

## Modulos entregues

```
src/extractors/chatgpt/project_sources.py      # download_project_sources()
scripts/chatgpt-download-project-sources.py    # wrapper CLI

# Novos metodos em api_client.py:
ChatGPTAPIClient.fetch_project_files(project_id)      # retorna list
ChatGPTAPIClient.get_project_file_download_url(fid, pid)  # retorna str|None
ChatGPTAPIClient.download_binary(url)                 # baixa bytes
```

Saida em `data/raw/ChatGPT Data <date>/project_sources/{project_id}/`:
- Cada file salvo com `file_name` original (sanitizado)
- `_files.json` com metadata de todos os files do project

## Comparação com ChatGPT asset_downloader (conversation files)

- **Conversation files** (ex: `sediment://`, `file-service://`): endpoint `/backend-api/files/download/{id}` sem query param funciona. 547/555 baixados no asset_downloader.
- **Project knowledge files** (`file-XXX` via gizmo): mesmo endpoint MAS requer `?gizmo_id={pid}`. Descoberto empiricamente via probe.

Mesmo file_id format (`file-XXX`) nos dois casos, mas regras de acesso diferentes — project knowledge é tratado como "confidential" e precisa de context do gizmo pra autorizar download.

## Uso futuro

Rodar após cada `chatgpt-export.py` quando quiser garantir backup completo:

```
python scripts/chatgpt-export.py           # convs incrementais
python scripts/chatgpt-reconcile.py <dir>  # merge historico
python scripts/chatgpt-download-assets.py  # files de convs
python scripts/chatgpt-download-project-sources.py  # files de projects  ← NOVO
```

Incremental via `skip_existing=True` por default — re-runs só baixam files novos.

---

# project_claude_ai_extractor_unlocked.md

---
name: Claude.ai extractor — ENTREGUE (API confirmada, pipeline rodando)
description: Extractor proprietário Claude.ai construído e validado em 24/abr/2026. Endpoints, resultados do full run, e follow-ups (reconciler, parser rewrite)
type: project
originSessionId: 046d1af5-d4a4-4965-933a-8bec35e69c87
---
# Claude.ai extractor — entregue em 24/abr/2026

Construído e rodado end-to-end em uma sessão. Raw completo em `data/raw/Claude Data 2026-04-24T11-28/`.

## Hipótese central confirmada

**Export oficial filtra dados. API ao vivo NÃO filtra.** Comprovação empírica: conv `2c8b8fee`, msg 22 — no export `file_uuid=null`, na API `file_uuid="dc593cfb-..."` + preview_url + thumbnail_url + dimensões.

## Full run — resultados

Export (`scripts/claude-export.py`) em **4m14s**:
- 828 convs (816 non-starred + 12 starred)
- 83 projects
- 0 erros

Asset download (`scripts/claude-download-assets.py`) em poucos minutos:
- 2.362 files descobertos
- 2.091 baixados (imagens + capas PDF)
- 271 blobs (texto .txt colado — não-baixáveis, mas texto já está em extracted_content)
- 0 erros
- 78MB de assets, 307MB raw total

**Imagens que o export oficial escondia:** 2.091 vs 1.530 estimados (+37% além do que achávamos).

**Project sources textuais:** 546 docs, **23.2M chars** de content extraído distribuídos em 66/83 projects. `DS01 - Governança de Dados` sozinho tem 1.6M chars (livro inteiro).

## Endpoints confirmados

```
# Listagem (paginação: limit máximo ≈ 1000, cap em 816 non-starred + 12 starred)
GET /api/organizations/{org_id}/chat_conversations_v2?limit=N&starred={bool}&consistency=eventual
  (retorna {"data": [...]})

# Conversa completa com árvore de mensagens
GET /api/organizations/{org_id}/chat_conversations/{conv_uuid}
    ?tree=True&rendering_mode=messages&render_all_tools=true&consistency=eventual

# Projects
GET /api/organizations/{org_id}/projects
GET /api/organizations/{org_id}/projects/{uuid}           # metadata (sem docs)
GET /api/organizations/{org_id}/projects/{uuid}/docs      # knowledge sources com content (schema: uuid, file_name, content, created_at)
GET /api/organizations/{org_id}/projects/{uuid}/files     # imagens/PDFs do project

# Assets (EXCEÇÃO: sem /organizations/)
GET /api/{org_id}/files/{file_uuid}/preview     # imagens (kind='image')
GET /api/{org_id}/files/{file_uuid}/thumbnail   # 400px — também serve pra capa de PDF (kind='document')
```

**`file_kind`** define variant correto:
- `image` → `/preview` (principal) + `/thumbnail` (opcional)
- `document` → só `/thumbnail` (capa da 1ª página renderizada — binário original NÃO é exposto)
- `blob` → não baixável (`.txt` colados)

## Estrutura do raw novo

```
data/raw/Claude Data <YYYY-MM-DDTHH-MM>/
├── conversations/{conv_uuid}.json   # árvore completa
├── projects/{project_uuid}.json     # metadata + docs[] (com content) + files[] (refs)
├── assets/
│   ├── {file_uuid}_preview.webp     # imagens full
│   └── {file_uuid}_thumbnail.webp   # opcional
├── discovery_ids.json
└── capture_log.json
```

Um arquivo JSON por conv → incremental trivial, retry por item.

## org_id do Marlon

`16a46b42-7916-4440-8b39-876380bdfccb` (hello.marlonlemes@gmail.com).
Capturado automaticamente de cookie `lastActiveOrg` pelo `auth.py::load_context`.

## Bloqueio Cloudflare resolvido

curl puro não passa. Playwright com profile persistente (`launch_persistent_context`) passa porque reusa `cf_clearance`/`__cf_bm` da sessão autenticada. Modo headless=True pra automação silenciosa. Flag `--disable-blink-features=AutomationControlled` removida a detecção básica de automation.

Quando `cf_clearance` expirar (dias-semanas), rodar `claude-login.py` de novo re-autentica.

## Módulos entregues

```
src/extractors/claude_ai/
├── __init__.py
├── auth.py               # login() + load_context(headless)
├── api_client.py         # ClaudeAPIClient com list_conversations/fetch_conversation/list_projects/list_project_docs/list_project_files/download_file
├── discovery.py          # discover() salva discovery_ids.json
├── fetcher.py            # fetch_conversations + fetch_projects (concorrência 3)
├── asset_downloader.py   # download_assets com lógica por file_kind
└── orchestrator.py       # run_export com modo incremental + --full + --smoke

scripts/
├── claude-login.py
├── claude-export.py
└── claude-download-assets.py
```

Padrão espelha `src/extractors/chatgpt/` — reuso conceitual alto.

## Follow-ups pendentes (backlog #40, #41, #42)

1. **#40 Reconciler** (`src/reconcilers/claude_ai.py`) — padrão `build_plan` igual ChatGPT. Preserva deletadas como `preserved_missing`. Excluir campos operacionais da comparação semântica (ver memory `project_reconcilers_enrichment_propagation`).
2. **#41 Parser rewrite** (`src/parsers/claude_ai.py`) — consumir raw novo, extrair thinking + tool_use/result (com MCPs) + citations + branches + project docs com content + summary + model por conv + settings. Schema bump em `Message`.
3. **#42 Integração pipeline** — substituir no `run_pipeline.py`/DuckDB, paralelizar com parser antigo como fallback, comparar contagens.

## Descobertas arquiteturais

- **Paginação silenciosa**: limit=500 → 500 convs, limit=1000 → 816 convs (cap). Se contagem crescer além, talvez precise cursor-based.
- **Campos novos expostos pela API que o export filtra**: `project_uuid` direto na conv, `session_id`, `current_leaf_message_uuid`, `stop_reason`, `settings` per-conv, `tool_search_mode`, `citations` em text blocks.
- **Bug incremental**: `_find_previous_raw()` inicialmente achava o próprio output_dir como anterior. Fix via `exclude=output_dir` parameter.
- **Incremental valida**: reuso do smoke (5 convs) validou que `updated_at` match copia diretamente sem re-fetch.

---

# project_gemini_extractor.md

---
name: Gemini extractor — ENTREGUE via batchexecute API
description: Extractor proprietário Gemini construído 24/abr/2026 usando API interna batchexecute. Resolveu tanto texto quanto imagens geradas pelo modelo e uploaded pelo user
type: project
originSessionId: 046d1af5-d4a4-4965-933a-8bec35e69c87
---
# Gemini extractor — entregue em 24/abr/2026

Construído e rodado end-to-end em uma sessão. Substitui o scraper DOM antigo (`scripts/gemini-export.py` foi reescrito do zero).

## Decisão arquitetural — Opção A venceu Opção B

Discussão inicial: fazer extractor via API (Opção A) ou refatorar scraper DOM existente (Opção B). Escolhemos A após probe de 1h confirmar:

- **API interna existe** via batchexecute (padrão Google, mesma família NotebookLM)
- **rpcids obfuscados mas estáveis** (não mudam com redesign de UI)
- **Imagens (user + model-generated) são acessíveis** via URLs presigned

A = mais rápido runtime (10min vs 40min DOM), mais estável long-term, consistente com extractors ChatGPT/Claude.ai.

## Endpoints mapeados

```
POST /_/BardChatUi/data/batchexecute?rpcids=<id>&bl=<build>&f.sid=<session>&hl=en&rt=c&_reqid=N
     Content-Type: application/x-www-form-urlencoded;charset=UTF-8
     X-Same-Domain: 1
     Body: f.req=<JSON>&at=<XSRF_TOKEN>
```

**rpcids core:**
- `MaZiqc(payload=[])` → lista TODAS as convs de uma vez (sem paginação quando ≤ ~50)
  - Schema: `[null, cursor, [[conv_id, title, ..., [epoch_secs, nanos], ...]]]`
- `hNvQHb(payload=[conv_id, 10, None, 1, [0], [4], None, 1])` → árvore completa da conv com turns + multiple alternative responses + image URLs

**rpcids descartados (não-conteúdo):**
- `DYBcR`, `Te6DCf`, `sJBwce`, `maGuAc` — banners/upsell
- `otAQ7b` — lista de modelos
- `cYRIkd` — extensions disponíveis
- `o30O0e` — user profile
- `CNgdBe` — **notebooks do NotebookLM** (integração cross-produto — útil pra NotebookLM extractor depois)
- `ESY5D` — feature flags

## Session params (extraídos do HTML da home)

- `SNlM0e` → `at` (XSRF token)
- `cfb2h` → `bl` (build label)
- `FdrFJe` → `f.sid` (session id)

Extração via regex em `batchexecute.py::extract_session_params()`. Re-extrai se expirar mid-run via `GeminiAPIClient.refresh_session()`.

## Response envelope parse

Google batchexecute usa `)]}'` prefix + length-prefixed chunks. Parser em `batchexecute.py::parse_response()` usa bracket-matching respeitando strings.

Inner format: `[["wrb.fr", rpcid, "<inner_json_as_string>", null, null, null, "generic"]]` — inner é JSON dentro de string escapada.

**Formatting crítico:** `json.dumps(payload, separators=(',', ':'))` (sem espaços) — Google rejeita formato com espaços.

## Imagens — dois tipos ambos acessíveis

Ambos vêm como URLs `lh3.googleusercontent.com/gg/<presigned>` no response do hNvQHb:

1. **Geradas pelo modelo** (Nano Banana etc) — 6-18 por conv típica
2. **Uploaded pelo user** — mix com as geradas no mesmo response

URLs são **presigned** — baixar logo (TTL curto, horas).

**Filtros de exclusão** (não-conteúdo que o regex pega mas deve pular):
- `faviconV2` — favicons de citações web
- `/lamda/images/` — logos de tools (SynthID)
- `/branding/` — logos Google (Calendar, Keep)
- `fonts.gstatic.com` — CSS fonts

Aplicados em `api_client.py::extract_image_urls()`.

## Resultado full run (24/abr/2026)

| Conta | Convs | Assets | Size | Erros |
|---|---|---|---|---|
| account-1 | 47 | 137 | 26MB | 0 |
| account-2 | 33 | 89 | 20MB | 1 (font.css, fixado) |
| **Total** | **80** | **226** | **46MB** | 0 |

Tempo total: ~7min (export + assets, ambas contas).

## Estrutura do raw novo

```
data/raw/Gemini Data/
├── account-1/
│   ├── 2026-04-24T12-33/                # timestamped dir
│   │   ├── conversations/{conv_uuid}.json  # árvore hNvQHb completa
│   │   ├── assets/{sha1_prefix}.{ext}      # imagens baixadas
│   │   ├── discovery_ids.json
│   │   ├── capture_log.json
│   │   ├── assets_manifest.json            # hash → {url, conv_id, content_type, size, filename}
│   │   └── assets_log.json
│   ├── MyActivity.html                  # legado do scraper — preservar
│   ├── gemini-enriched.json             # legado
│   └── gemini-full-export.json          # legado
└── account-2/
    └── 2026-04-24T12-36/                # mesma estrutura
```

**Legacy preservado** intencionalmente — tem timestamps precisos do MyActivity que podem ser cross-referenced no futuro (enrichment de timestamps). Não usar pra extração nova.

## Multi-conta

Um profile por conta em `.storage/gemini-profile-{N}/`. Login manual 1x por profile. Subsequent runs usam `--account N` pra carregar o profile certo. Não há "switch de conta" dentro de uma sessão — cada run carrega 1 profile.

```bash
python scripts/gemini-login.py --account 1   # 1x only
python scripts/gemini-login.py --account 2   # 1x only
python scripts/gemini-export.py --account 1
python scripts/gemini-export.py --account 2
python scripts/gemini-download-assets.py --account 1
python scripts/gemini-download-assets.py --account 2
```

## Módulos entregues

```
src/extractors/gemini/
├── __init__.py
├── batchexecute.py       # helpers Google RPC: session params + parse_response + call_rpc
├── auth.py               # login() + load_context(headless, account)
├── api_client.py         # GeminiAPIClient + extract_image_urls + EXCLUDE_PATTERNS
├── discovery.py          # discover() salva discovery_ids.json
├── fetcher.py            # fetch_conversations com concurrency 2
├── asset_downloader.py   # download_assets + manifest por sha1 hash
└── orchestrator.py       # run_export incremental por created_at_secs

scripts/
├── gemini-login.py            # preservado (ja existia, padrão compatível)
├── gemini-export.py           # REESCRITO — agora usa API em vez de scrape
└── gemini-download-assets.py  # novo
```

## Comparação vs extractors anteriores

| Dimensão | ChatGPT | Claude.ai | Gemini |
|---|---|---|---|
| API type | REST (`/backend-api/`) | REST (`/api/organizations/`) | RPC (batchexecute) |
| Complexidade | Baixa | Baixa | Média (envelope parse) |
| Auth | Bearer token | Cookie context | Cookie + SNlM0e |
| Imagens | `/files/download/{id}` | `/files/{uuid}/preview` | URLs presigned inline |
| Paginação | offset/limit | limit (sem cursor até cap) | sem paginação (tudo em 1 chamada) |
| Multi-account | 1 profile default | 1 profile default | 2 profiles (account 1, 2) |
| Runtime full | ~4-30min | ~4min | ~3min |

## Follow-ups

Nenhum bloqueador pro extractor. Pendente:
- Parser (ainda usa scraper antigo `gemini-enriched.json`) — quando for fase de parsers
- Reconciler (pattern build_plan) — quando quiser deletar convs do servidor sem perder histórico

## Antigo vs novo — complementares, NÃO substituíveis (descoberto 27/abr/2026)

Comparação MD5 dos assets antigos (scraper DOM, Mar 27) vs novos (batchexecute, Abr 24):

- **Zero match por hash:** 0/100 em account-1, 0/57 em account-2
- **Tamanhos diferentes:** antigo mediana 153KB / max 59MB; novo mediana 39KB / max 5.6MB
- **Tipos diferentes:** antigo capturou 7 markdowns sem extensão (`CLAUDE-<hash>`, `MEMORY-<hash>`); novo identifica corretamente 23 .md + 23 .json + 2 .svg

**Hipótese:** scraper DOM antigo pegou anexos originais (uploads do user em alta resolução); batchexecute novo pega versões renderizadas/thumbnail menores. Antigo é mais fiel em fidelidade individual; novo é mais completo em cobertura e identificação de tipo.

**Decisão (27/abr/2026):** preservar ambos no DVC. Investigação fundo (B — comparar 5-10 amostras casadas pra confirmar se novo é thumbnail do antigo) fica pendente. Não deletar até parser novo rodar e validar qual conjunto é autoritativo.

---

# project_notebooklm_rpcs_complete.md

---
name: NotebookLM — TODOS os rpcids mapeados, extractor 100% API viável
description: Mapeamento completo dos rpcids do NotebookLM incluindo hizoJc (source content extraído + imagens de página). Probe 24/abr/2026
type: project
originSessionId: 046d1af5-d4a4-4965-933a-8bec35e69c87
---
# NotebookLM — mapa completo dos rpcids (24/abr/2026)

Investigação empírica via DevTools + probes Playwright. **Todos os RPCs centrais mapeados**, incluindo o novo `hizoJc` que retorna source content extraído chunk-by-chunk.

## Descoberta-chave: audio via fetch direto + source content via hizoJc

- **Audio download via fetch direto**: URL do `gArtLc` (`lh3.googleusercontent.com/notebooklm/{token}`) redireciona 2x até chegar em `rr1---sn-*.googlevideo.com/videoplayback?...` que serve audio/mp4 real (17MB confirmado). Requer cookies da sessão.
- **Source content via `hizoJc`**: endpoint retorna texto extraído do PDF chunk-by-chunk com offsets + URLs de cada página renderizada. **Resolve o gap que o scraper antigo não preenchia**.

## Endpoint base

```
POST https://notebooklm.google.com/_/LabsTailwindUi/data/batchexecute
  ?rpcids={rpcid}
  &source-path=/notebook/{notebook_uuid}   # opcional, scopa request
  &bl={build_label}                         # ex: boq_labs-tailwind-frontend_20260422.12_p0
  &f.sid={session_id}
  &hl=en&_reqid={N}&rt=c

Body (form-urlencoded):
  f.req=[[["rpcid", "<payload_as_json_string>", null, "generic"]]]
  at={xsrf_token}   # SNlM0e extraído do HTML
```

**DIFERENÇA IMPORTANTE vs Gemini:** NotebookLM usa `/_/LabsTailwindUi/data/batchexecute`, Gemini usa `/_/BardChatUi/data/batchexecute`. Todo o resto do protocolo é idêntico.

## Mapa completo dos rpcids

| rpcid | Função | Payload | Observações |
|---|---|---|---|
| `ub2Bae` | Lista de notebooks da conta (hero page) | `[[2]]` | ~477KB, notebooks com metadata rica |
| `wXbhsf` | Notebook metadata + sources list | `[null,1,null,[2]]` | Notebook atual com sources (UUID + nome + size + timestamps) |
| `rLM1Ne` | Metadata básica | `["{notebook_uuid}",null,[2],null,0]` | Subset de wXbhsf |
| `VfAZjd` | Guide (summary + suggested questions) | `["{notebook_uuid}",[2]]` | Resumo auto-gerado |
| `khqZz` | Chat history | `["{notebook_uuid}",null,null,[2]]` | Conversas do user com o modelo |
| `cFji9` | Notes/briefs (user-generated) | `["{notebook_uuid}",null,null,[2]]` | Notas salvas + briefs markdown |
| `gArtLc` | Audio overviews + URLs | `[[2,null,null,[1,null,...]]]` | Lista de audios com URLs presigned |
| **`hizoJc`** | **Source content** (texto extraído + imagens por página) | `[["{source_uuid}"],[2],[2]]` | **CRÍTICO**: resolve o gap do scraper antigo |
| `hPTbtc` | Mind map UUID (feature nova) | `[[],null,"{notebook_uuid}",20]` | Retorna UUID do mind map se existir |
| `JFMDGd`, `ZwVcOc`, `ozz5Z`, `sqTeoe`, `e3bVqc` | Settings/UI/user info | varia | Não-conteúdo, descartáveis |

## Estrutura do response hizoJc (source content)

```json
[
  [["{source_uuid}"], "filename.pdf", [null, size_bytes, [ts_secs, ts_nanos], ...]],
  null, null,
  [[[
    [0, 1, [[[0, 1, null, ["https://lh3.googleusercontent.com/notebooklm/...=w1280-h1169-v0", null, "{page_uuid}"]]]]],
    [1, 2, [[[1, 2, null, ["https://..._page2.../=w747-h1280-v0", null, "{page_uuid}"]]]]],
    [2, 34, [[[2, 34, ["TCC em Data Science e Analytics "]]], [null, 4]]],
    [34, 61, [[[34, 61, ["áreas e linhas de pesquisa "]]], [null, 6]]],
    [61, 109, [[[61, 109, ["Rogiene Batista dos Santos Fernando Vasconcelos "]]]]],
    ...
  ]]]
]
```

**Schema dos chunks:**
- `[start_offset, end_offset, [[[start, end, ["chunk_text"]]], [null, style_hint]]]`
- `style_hint=4` parece ser heading nivel 2, `style_hint=6` heading nivel 3 (confirmar empírico)
- Chunks com URL em vez de texto são **imagens de página renderizadas** (PDFs viram sequência de páginas-imagem + texto extraído)
- `start/end` são offsets em chars do documento linearizado completo

## Reconstruindo um source completo

Pseudo-código:
```python
def reconstruct(hizoJc_response):
    chunks = hizoJc_response[3][0][0]  # array de chunks
    text_parts = {}
    page_images = []
    for chunk in chunks:
        start, end, inner = chunk[0], chunk[1], chunk[2]
        first = inner[0][0]
        if len(first) >= 4 and isinstance(first[3], list) and first[3] and first[3][0].startswith("https://"):
            # Chunk é imagem de página
            page_images.append({"start": start, "url": first[3][0], "page_uuid": first[3][2]})
        else:
            # Chunk é texto
            text_parts[start] = first[2][0]  # o texto
    # Reconstrói ordem
    ordered_text = "".join(text_parts[k] for k in sorted(text_parts.keys()))
    return ordered_text, page_images
```

## Session params (extração do HTML)

Mesmos do Gemini (compartilham infra Google):
- `SNlM0e` → `at` (XSRF token)
- `cfb2h` → `bl` (build label)
- `FdrFJe` → `f.sid` (session id)

Extrair com regex do HTML da home `/notebook/{uuid}` ou da lista.

## Download de assets

**Áudio/vídeo/PDF/PNG (Audio Overview outputs):**
- `gArtLc` retorna URLs `lh3.googleusercontent.com/notebooklm/{token}`
- `GET` com cookies da sessão → 302 → rd-notebooklm → 302 → googlevideo.com
- Timeout default Playwright (30s) é curto — usar 120s+

**Imagens de página de PDFs (source content):**
- URLs vêm do `hizoJc` response
- Mesmo padrão `lh3.googleusercontent.com/notebooklm/...=w{w}-h{h}-v0`
- Baixáveis diretamente

**Sources não-baixáveis como binário original:**
- NotebookLM funciona como RAG: converte tudo em texto + páginas renderizadas
- Original PDF/docx/MP3 NÃO é exposto via API — só a versão processada
- Mas a versão processada via `hizoJc` inclui TUDO que o modelo usa: texto extraído + thumbnails das páginas

## Scraper antigo (`scripts/notebooklm-download.py`)

Já funcional mas com limitações:
- ✅ Captura metadata, guide, chat, notes, audios
- ✅ UI-click download de audio/slides/PDFs/infográficos
- ❌ **NÃO captura source content** (gap resolvido com hizoJc)
- ❌ Não é incremental
- ❌ Viewport 1920×1080 obrigatório (UI click)
- ❌ Bilíngue "Mais"/"More"
- ❌ Storage em `~/.notebooklm/` (não padrão .storage/ como resto)

## Plano do novo extractor

Estrutura espelhando Gemini/Claude.ai:

```
src/extractors/notebooklm/
├── __init__.py
├── batchexecute.py       # reusar 80% do Gemini (URL base diferente)
├── auth.py               # profiles .storage/notebooklm-profile-{account}/
├── api_client.py         # todos os rpcids acima
├── discovery.py          # ub2Bae → lista de notebooks por account
├── fetcher.py            # rLM1Ne + VfAZjd + khqZz + cFji9 + gArtLc + hizoJc per source
├── asset_downloader.py   # audio (gArtLc URLs) + page images (hizoJc URLs) com timeout 120s
└── orchestrator.py       # incremental, 3 accounts

scripts/
├── notebooklm-login.py             # 3 contas: hello, marloon, more.design
├── notebooklm-export.py            # substitui notebooklm-download.py
└── notebooklm-download-assets.py   # novo
```

Raw output:
```
data/raw/NotebookLM Data/
├── {account_name}/
│   ├── {YYYY-MM-DDTHH-MM}/
│   │   ├── notebooks/{notebook_uuid}.json    # meta+guide+chat+notes+audios_meta
│   │   ├── sources/{source_uuid}.json        # texto extraído + refs de páginas
│   │   ├── assets/
│   │   │   ├── {audio_uuid}.m4a
│   │   │   ├── {audio_uuid}.pdf              # slides
│   │   │   └── {source_uuid}/page_{N}.webp   # páginas renderizadas
│   │   ├── discovery_ids.json
│   │   └── capture_log.json
```

## 3 contas

- hello.marlonlemes (3.5GB raw existente)
- marloonlemes (896MB)
- more.design (594MB)

Login 1x por conta em profile separado.

## Estimativa de trabalho

- batchexecute.py (reuso) + auth: 30min
- api_client.py (9 rpcids): 1h
- discovery + fetcher: 1h
- asset_downloader (audio + page images): 1h
- orchestrator incremental: 45min
- 3 logins + first runs: 30min

**Total: ~4h** pra extractor completo + data dos 3 accounts. Comparado às dezenas de horas do scraper antigo.

---

# project_notebooklm_complete.md

---
name: NotebookLM extractor 100% completo (2 contas)
description: 9 tipos de outputs mapeados (Audio/Video/Slide Deck/Blog/Flashcards/Quiz/Data Table/Infographic/Mind Map). Reconciler + incremental + URL refresh funcionando. 1.874 arquivos, 0 erros.
type: project
originSessionId: 046d1af5-d4a4-4965-933a-8bec35e69c87
---
Estado em 24/abr/2026 22:30. Todos os 9 outputs gerativos do NotebookLM mapeados via probe headful + `gArtLc`/`cFji9`. Captura proprietária 100% funcional pra 2 contas.

**9 tipos de outputs identificados** (gArtLc):
- type=1 Audio Overview (m4a, lh3 URL)
- type=2 Blog Post / Report (texto via v9rmvd)
- type=3 Video Overview (mp4, lh3 URL em ao[8][1])
- type=4 Flashcards / Quiz (JSON via v9rmvd)
- type=7 Data Table (JSON via v9rmvd)
- type=8 Slide Deck (PDF + PPTX via contribution.usercontent — `ao[16][-2]` PDF, `ao[16][-1]` PPTX)
- type=9 Infographic (JSON via v9rmvd)

**Mind Map**: NÃO via gArtLc — vem inline no `cFji9` (notes) como string JSON `{"name", "children":[...]}`. Heurística: começa com `{`. Briefs no mesmo cFji9 com texto narrativo.

**Why:** descobri ao baixar type=8 que o conteúdo era PDF (magic bytes `%PDF-1.4`) e PPTX (magic `PK..`), não vídeo. Antes eu chamava errado de "Video Overview". Type=3 é o Video Overview real (mp4).

**Reconciler v2** (`src/reconcilers/notebooklm.py`): build_plan compara update_time do discovery, FEATURES_VERSION=2 força refetch quando rpcid novo é adicionado. Padrão funcionando.

**Resultado captura:**
- hello: 95 nb / 85 audios / 12 videos / 32 slide deck files / 62 text artifacts / 77 notes / 51 mind maps / 1344 source pages
- marloon: 48 nb / 34 audios / 4 videos / 4 slide deck files / 21 text artifacts / 96 notes / 53 mind maps
- 1.874 arquivos totais, 0 erros últimas rodadas

**How to apply:** captura completa via `notebooklm-export.py` + `notebooklm-reconcile.py` + `notebooklm-download-assets.py` (com `--copy-from-prev` automático evitando re-download massivo). Pra refetch de URLs expiradas, basta rodar export + download — script copia assets do raw anterior, baixa só novidades. Próximas rodadas serão rápidas.

**O que NÃO é viável:** binários originais dos sources (PDFs uploadados pelo user) — NotebookLM converte tudo em texto pro RAG, não preserva. Texto extraído via hizoJc cobre.

**12 audios "órfãos" no hello**: arquivos no disco mas não no schema atual — servidor regenerou/substituiu. Preservados como bonus.

**Pendente:** parser novo pra integrar no pipeline `data/unified` (#41 família), mesma família dos outros parsers de raws novos.

---

## Update 2026-04-25: incremental via lite-fetch

**Problema descoberto:** abrir um notebook na UI bumpa `update_time` do servidor mesmo sem mudança. Por isso `update_time` do `wXbhsf` é unreliable como sinal de "isso mudou de verdade".

**Solução:** lite-fetch antes de full fetch. Pra cada notebook descoberto, fetcha 3 RPCs baratos (rLM1Ne + cFji9 + gArtLc) em paralelo (c=8) → compara com raw anterior usando `_eq_lenient` (ignora timestamps voláteis + None vs valor) → decide:
- **iguais semanticamente** → copy notebook + sources do raw anterior (zero fetch full)
- **diferentes** → full fetch

**Resultado validado:** 1ª capture (sem prev) 8m36s. 2ª capture imediata: **2m09s**. 75% economia em re-runs. Detecta corretamente notebooks acessados na UI (que bumparam ts mesmo sem mudança real do conteúdo) — esses caem em full fetch desnecessariamente, é o trade-off.

**Como usar:**
- Atualizar 1: `notebooklm-export.py --account hello --notebook UUID` → ~46s (skip lite-fetch)
- Atualizar tudo: `notebooklm-export.py --account hello` → ~2min em re-run idempotente, ~8min em primeira run
- Forçar full: `--full`

---

## Update 2026-04-27: cobertura legacy vs novos (auditoria pré-cleanup)

**Auditoria do `data/raw/NotebookLM Data/` antes de definir baseline pra DVC.** Comparação por hash MD5.

### hello.marlonlemes (11GB)
- 90 pastas UUID legacy (~3.5GB, mtime Mar 30) com 87 áudios
- 2 full runs novas: T14-18 (3.8GB, 1180 hashes) e T22-21 (3.7GB, 1149 hashes) — 1144 em ambos, 36 só T14-18, 5 só T22-21
- 5 runs incrementais/parciais (~140MB, sem assets)
- **18 áudios legacy únicos** não presentes nos novos (irrecuperáveis no servidor)

### marloonlemes (2.9GB)
- 48 UUIDs legacy (~897MB) com 30 áudios
- 2 timestamped: T17-06 (1.0GB, 205 hashes) e T23-31 (1.0GB, 200 hashes)
- T17-06 é **superset** de T23-31 (T23-31 tem zero exclusivos)
- **2 áudios legacy únicos** não presentes nos novos

### more.design (594MB) — IRRECUPERÁVEL
- 11 UUIDs legacy, 9 com áudios (13 áudios totais)
- **Sem timestamped** — extractor novo não rodou (sem acesso à conta)
- Trabalho profissional (Clube Smiles NPS, jornada, fadiga, NPS Onda 2, etc)
- **Tratamento:** intocável + replicação obrigatória no DVC. Única cópia que existe.

### _backups/NotebookLM-2026-04-24 (3.9GB)
- `hello-T14-18` (3.0GB): 973 hashes — 100% subset do Data/T14-18 (que tem 1180)
- `marloon-T17-06` (888MB): 38 hashes — 100% subset do Data/T17-06 (que tem 205)
- **Redundante** — cleanup seguro

### Cleanup planejado
| Ação | Economia | Custo |
|---|---|---|
| Descartar `_backups/` | 3.9GB | 0 |
| Descartar marloon T23-31 | 1.0GB | 0 |
| Extrair 18 áudios únicos hello + descartar legacy | 3.4GB | 0 |
| Extrair 2 áudios únicos marloon + descartar legacy | 800MB | 0 |
| Manter T14-18 hello, descartar T22-21 | 3.7GB | 5 hashes perdidos |
| **Total potencial** | **~12.8GB** | 5 arquivos |

Constraint: `more.design/` (594MB) preservar 100%.

---

# project_notebooklm_video_overview.md

---
name: NotebookLM Video Overview descoberto
description: type=8 não é Audio Overview, é Video Overview — slides + mp4. Bug no extract_audio_urls pega thumbnail em vez de vídeo
type: project
originSessionId: 046d1af5-d4a4-4965-933a-8bec35e69c87
---
Descoberto 24/abr/2026. Schema `ao[2] == 8` no `gArtLc` é **Video Overview** (feature nova do NotebookLM 2025), não Audio Overview.

**Estrutura ao[16]:**
- `[null, 'pt-BR']` header
- title
- Lista de slides: `[[slide_url_png, 1376, 768], alt_description, slide_text]`
- 2 URLs finais em `contribution.usercontent.google.com/download?c=...` (video/audio reais)

**Why:** 41 Video Overviews descobertos (36 hello + 5 marloon) em 24/abr. O extractor atual (`_extract_audio_urls` em `src/extractors/notebooklm/asset_downloader.py`) usa regex e pega a primeira URL — que é o 1º slide PNG, não o vídeo. Por isso 41 arquivos `.m4a` baixados eram PNGs renomeados (agora `audio_thumb_*.png`).

**How to apply:** ao implementar download de type=8, (1) detectar tipo, (2) parser ao[16][-2] pra URL de contribution.usercontent.google.com, (3) extensão .mp4, (4) baixar também os N slides PNG, (5) capturar alt_description + slide_text por slide (conteúdo rico pro estudo). Checklist completo em `docs/research/notebooklm-pending-work.md`.

---

# project_reconcilers_enrichment_propagation.md

---
name: Reconcilers devem comparar enrichment semantico, nao so update_time
description: Padrao aprendido 23/abr/2026. build_plan deve comparar campos _* semanticos (injetados pelo orchestrator) alem do update_time do servidor, excluindo operacionais como _last_seen_in_server. Senao enrichment nao propaga no rerun OU reconcile vira sempre full rewrite. Aplicar a reconcilers novos (Claude.ai, Gemini, etc)
type: project
originSessionId: 3886db21-920d-4d69-b4e4-4496ded0a5dc
---
Reconcilers (`src/reconcilers/<source>.py`) comparam raw atual vs merged anterior pra decidir qual versao de cada conv usar. Criterio ingenuo = `update_time` do servidor.

**Why:** orchestrator injeta campos `_*` (enrichment local — `_project_name`, `_project_id`, `_archived`, `_truncation_recovered`, `_last_seen_in_server`) que nao existiam no raw da API. Esses campos NAO alteram `update_time`. Rerun do reconciler ingenuo mantem merged antigo sem enrichment novo. Bug real: ChatGPT 23/abr/2026, 1042 convs ganharam `_project_name` que nao propagou ate o fix.

**Fix correto exige duas regras combinadas:**

1. Comparar campos `_*` alem de `update_time` (senao enrichment novo nao propaga)
2. Excluir campos operacionais da comparacao (senao reconcile vira sempre full rewrite)

```python
# src/reconcilers/<source>.py

# Campos _* operacionais (mudam a cada captura mesmo sem mudar a conv).
# Excluidos da comparacao de enrichment no build_plan.
OPERATIONAL_ENRICHMENT = {"_last_seen_in_server"}

# dentro de build_plan:
curr_enrich = {k: v for k, v in curr.items()
               if k.startswith("_") and k not in OPERATIONAL_ENRICHMENT}
prev_enrich = {k: v for k, v in prev.items()
               if k.startswith("_") and k not in OPERATIONAL_ENRICHMENT}
if curr_ut > prev_ut or curr_enrich != prev_enrich:
    to_use.append(cid)
else:
    to_copy.append(cid)
```

**Por que blacklist (nao whitelist):**

- Default "propagar" e alinhado ao espirito do reconcile (conservador a perder, liberal a ganhar info nova)
- Whitelist gera bug silencioso: se adicionar campo semantico novo no futuro e esquecer de registrar, nao propaga, ninguem nota ate abrir o parquet
- Blacklist inverte o default: novos campos propagam a menos que explicitamente marcados como operacionais

**Criterio pra blacklist:** campo muda a cada captura sem a conv ter mudado. Exemplos operacionais:
- `_last_seen_in_server` (timestamp da visita) — confirmado operacional
- Candidatos futuros: `_capture_timing`, `_retry_count`, `_fetch_duration`

**NAO sao operacionais (ficam fora da blacklist):**
- `_project_name`, `_project_id`: info semantica da conv
- `_archived`: estado real da conv no servidor
- `_truncation_recovered`: debativel — marca fato da captura daquela conv especifica (nao muda toda run, so quando houve truncagem). Por ora fica semantico. Mover pra blacklist so se virar "timestamp do momento da verificacao".

**Aplicado em:** ChatGPT 23/abr/2026 (`src/reconcilers/chatgpt.py`). Commits: `9905b61` (comparar `_*`) + `a30abfc` (blacklist `_last_seen_in_server`). 13 testes, incluindo `test_build_plan_only_operational_enrichment_diff_goes_to_copy`.

**Idempotencia validada:** rerun do reconcile contra mesmo raw/merged retorna `updated=0, copied=N` (zero trabalho redundante).

**How to apply:**
- Sempre que criar reconciler novo (Claude.ai, Gemini, etc), `build_plan` deve ter essa comparacao + blacklist
- 3 testes obrigatorios: enrichment semantico diff → `to_use`, enrichment semantico igual → `to_copy`, operacional diff + semantico igual → `to_copy`
- Ao adicionar campo `_*` novo no orchestrator, decidir explicitamente: semantico (default, propaga) ou operacional (adicionar na blacklist)
- Alternativa elegante: quando tiver 2+ reconcilers, extrair helper em `src/reconcilers/base.py` com blacklist parametrizavel por fonte

---

# project_claude_code_future_work.md

---
name: Claude Code — enrichment futuro (imagens + metadados)
description: Achados sobre dados do Claude Code que o parser atual descarta, identificados 2026-04-24 durante discussão do extractor Claude.ai
type: project
originSessionId: 046d1af5-d4a4-4965-933a-8bec35e69c87
---
# Claude Code — enrichment pendente (fora do foco atual)

Investigado em 2026-04-24, postergado em favor do extractor Claude.ai. **Não iniciar sem fechar Claude.ai primeiro.**

## Imagens base64 inline

**O que tem no raw:** Claude Code salva imagens do usuário **embutidas em base64 direto no JSONL** (campo `content[].source.data` em blocks type=image).

```json
{
  "type": "image",
  "source": {
    "type": "base64",
    "media_type": "image/jpeg",
    "data": "/9j/4AAQSkZJRg..." // 272404 chars numa amostra real
  }
}
```

**Escala:** varredura de 5 sessions amostradas = **445 image blocks**. Extrapolando pros ~474 human_ai sessions, **milhares de imagens** estão no disco, invisíveis ao banco.

**`~/.claude/image-cache/` é UI disposable** — não é authoritative. Só 2 dirs lá na análise (046d1af5..., c9a651bc...). **Não usar como fonte** — usar o JSONL direto.

## Outros campos descartados pelo parser Claude Code

- `message.usage` (16 msgs amostradas) — tokens/custo por msg
- `gitBranch`, `cwd`, `permissionMode` (per-session contexto operacional)
- `attachment` records (20 amostrados) — separado de image blocks
- `image` blocks especificamente (445 na amostra) — 100% descartados hoje

Content types já capturados pelo parser: text, tool_use, tool_result, thinking.

## Plano quando atacar (0.5-1d estimado)

1. Em `src/parsers/claude_code.py`, no loop de content blocks, adicionar case `type == "image"`:
   - Decodificar `source.data` (base64)
   - Extensão via `source.media_type` (`image/jpeg` → `.jpg`, `image/png` → `.png`)
   - Salvar em `data/raw/Claude Code Data/_images/{session_id}/{msg_seq}_{block_idx}.{ext}`
   - Registrar path em `attachment_names` do Message
2. Adicionar `usage_tokens` como campo opcional em Message (ou events? decidir)
3. Schema bump: `cwd`, `gitBranch` na Conversation (contexto operacional — útil pra análise cross-projeto)
4. Teste: reparsear 1 session, checar contagem de imagens salvas

**Efeito colateral desejável**: após reparse, `data/raw/Claude Code Data/` vai ter pasta `_images/` espelhando conversation_id. Backup DVC precisa ajuste (raw já pendente #28).

## Sobre Codex — related finding

`context_compacted` é um event_msg type específico do Codex (3 amostras nas sessões analisadas). **Conecta diretamente com o tópico de fragmentação de contexto** (item #23 no backlog sobre topic_id de continuação de chat). Bom sinal pra capturar.

---

