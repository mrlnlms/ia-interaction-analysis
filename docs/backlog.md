# Backlog do Projeto

Estado em 14/abr/2026. Serie canonica 00-04 completa (`notebooks/main/`). O **04-analise-storyline.md** e hoje o ponto de entrada unico pra revisao — tem mapa pos-hoc das 6 etapas da categorizacao (0-5) com dividas declaradas, 5 analises com gradiente de dependencia, checklist priorizado de dividas, e roteiro pra sessao futura (humano ou LLM).

> **2026-04-27 — Captura migrou pra projeto separado:** extractors, reconcilers
> e sync orquestradores agora vivem em `~/Desktop/multi-ai-session-data-extractor/`.
> ChatGPT entregue la com sync 5 etapas (capture + hardlink + assets + sources +
> reconcile, com fail-fast contra discovery flakey e preservation de sources removidas).
> Itens deste backlog relacionados a captura (#11 ingestao continua, #16-19 sub-itens
> de fail-fast/parser/etc) **devem ser executados la**, nao aqui. Backlog do projeto
> novo: ver `~/Desktop/multi-ai-session-data-extractor/CLAUDE.md`. Memory:
> `project_two_projects_split.md`.

---

## Mapa de ataque — tabela consolidada

Indice priorizado de tudo que esta aberto. Ordem: **Infra/Backup → Bugs → Categorizacao → Analise → Ingestao continua → Serie canonica → Enrichment → EDA**. Atualizar marcando `[x]` quando concluir e mover pra "Concluido" (ou manter aqui com check pra preservar contexto recente).

| # | Status | Area | Item aberto | Esforco | Impacto | Dependencia |
|---|---|---|---|---|---|---|
| 1 | [~] | **Infra/Backup** | DVC + Google Drive configurado (OAuth client proprio em `ai-interaction-dvc`). `curated`, `processed`, `unified` sincronizados. `raw/` pendente — ver #28. Runbook: `docs/dvc-runbook.md` | Baixo | **Critico** — parcialmente resolvido | — |
| 2 | [x] | **Bugs (premissa invertida em 23/abr/2026)** | ~~Voice mode não está no export~~. Errado — API interna do ChatGPT (`/backend-api/conversation/{id}`) retorna `audio_transcription` completo (user + assistant) via dicts em `parts`. Captura Python (`src/extractors/chatgpt/`) confirmou: 131 transcripts em 9 convs. Parser atual ignora (trata `parts` como string). Fix real → #29 (parser rewrite). Memory `project_chatgpt_voice_not_bug.md` atualizada | — | — | Substituído por #29 |
| 3 | [x] | **Bugs** | `src/merge.py:54` — trocar `keep="first"` pra `keep="last"` + fix scope do `before` (pre-existente). Fix de parser agora propaga sem apagar unified/. Teste novo em `tests/test_merge.py::test_merge_processed_novo_ganha_sobre_unified_antigo` | Baixo | Baixo | — |
| 4 | [ ] | **Categorizacao (Etapa 5)** | Refatorar sub_sub como topic primario (inversao pragmatica) | Medio | Alto — bloqueia rodada 3 | Nenhuma |
| 5 | [ ] | **Categorizacao (Etapa 5)** | Revisar bulk do dia 4 do nb 15 (4/abr 12h14) | Medio | Alto — possiveis erros contaminam 04 | Nenhuma |
| 6 | [ ] | **Categorizacao (Etapa 5)** | Consolidar sub_subs genericos produzidos sob fadiga (dias 4-5) | Medio | Medio | #4 (pode fazer junto) |
| 7 | [ ] | **Categorizacao (Etapa 5)** | Auditoria de consistencia expandida (alem de topic_promote) | Baixo | Medio — preventivo | Nenhuma |
| 8 | [x] | **Categorizacao (Etapa 5)** | ~~Limpar leaks multi-membership~~. Resolvido via **camada complementar**: nb 16 (`16-consolidacao-single-pg.qmd`) gera `entity_hierarchy_consolidated.parquet` (single-PG, 1 row/conv). Original preservado. Fix adicional: 1 conv `b84524fe` (Social Sciences Academic Guide) saiu de Studies→Deep Dive pra Studies→Areas de Interesse→Filosofia | Baixo | Medio | — |
| 9 | [ ] | **Analise** | `notebooks/analysis/main-04/00-base-plataforma-projeto.qmd` — Sankey baseline sem inferencia | Baixo | Alto — chao inquestionavel | Nenhuma |
| 10 | [ ] | **Analise** | Re-rodar P-mode e R-mode do 04 apos finalizacao da categorizacao | Baixo | Alto | #4, #5, #6 |
| 11 | [~] | **Ingestao continua** | Estender incremental web. **ChatGPT concluído** em 23/abr/2026 via `src/extractors/chatgpt/` + reconciler (1161 convs capturadas, 113MB raw). Pendente: Gemini, Qwen, DeepSeek, Perplexity, NotebookLM | Alto | Alto | Nenhuma |
| 12 | [ ] | **Ingestao continua** | Automatizar `copy_cli_data.py` (hook CC / cron / launchd) — gap de 14 dias em abr/2026 | Baixo | Medio | Nenhuma |
| 13 | [ ] | **Ingestao continua** | Tratar `projects.json` + `memories.json` no fluxo incremental | Medio | Medio | Nenhuma |
| 14 | [ ] | **Ingestao continua** | Refatorar hardcode Mar 26 + Mar 30 no `run_pipeline.py:97-122` | Baixo | Baixo | #11 |
| 15 | [ ] | **Ingestao continua** | Politica pra conversas atualizadas entre runs (snapshot curated antigo) | Medio | Medio | Nenhuma |
| 16 | [ ] | **Ingestao continua** | Script de ingestao por URL (Playwright pra Claude.ai/ChatGPT) | Alto | Baixo | Nenhuma |
| 17 | [ ] | **Infra** | Criar `data/curated/` como diretorio protegido + passo de enrichment pos-merge no pipeline | Medio | Medio | Nenhuma |
| 18 | [ ] | **Infra** | Versionamento de dados (timestamp de ingestao por registro, git tag por run, DVC) | Alto | Medio | Nenhuma |
| 19 | [ ] | **Serie canonica** | `notebooks/main/02-padronizacao` storyline | Medio | Medio | Nenhuma |
| 20 | [ ] | **Serie canonica** | `notebooks/main/03-categorizacao` storyline | Medio | Medio | #4 (ideal esperar refatoracao) |
| 21 | [ ] | **Serie canonica** | `notebooks/main/00-home` — indice narrativo | Baixo | Baixo | #19, #20 |
| 22 | [ ] | **Enrichment algoritmico** | Calibrar threshold episode_id + rodar `validate_episode_window.py` + integrar no pipeline | Medio | Medio | Nenhuma |
| 23 | [ ] | **Enrichment curado** | topic_id — continuacao de chat por fragmentacao de contexto (comparar pre/pos Claude Code 1M) | Alto | Medio | Nenhuma |
| 24 | [ ] | **Enrichment curado** | Consolidar modelo V3 (reclassificar 152 topics como domains) — alternativa ao modelo atual | Alto | Baixo | #4 |
| 25 | [ ] | **EDA / Analise** | Subagents: padroes de delegacao AI-AI, modelos (opus/haiku/sonnet), nesting, trabalho delegado | Medio | Medio — lente de agentividade | Nenhuma |
| 26 | [ ] | **EDA / Analise** | Comparative prompting expandido (incluir CLIs na deteccao) | Medio | Baixo | Nenhuma |
| 27 | [ ] | **EDA / Analise** | Cruzamento temporal Archaeologist (2003-2022, 21 anos) + AI (2022-2026) + Qualia (612 commits) | Alto | Alto — achado historico | Nenhuma |
| 28 | [ ] | **Infra/Backup** | **URGENTE** — Subir `data/raw/` (7.5GB, inclui 4.7GB NotebookLM binarios) pro DVC apos decidir como NotebookLM entra no pipeline. Comando: `dvc add data/raw && dvc push`. Enquanto isso, raw esta sem backup externo — 1 rm acidental perde tudo | Baixo | **Critico** — raw e irrecuperavel (scrape NotebookLM nao e reproduzivel) | Decisao sobre tratamento NotebookLM no pipeline |
| 29 | [ ] | **ChatGPT capture follow-up** | **Parser rewrite** (novo spec) — atualizar `src/parsers/chatgpt.py` pra consumir raw novo de `data/merged/ChatGPT/<date>/`: reconhecer `audio_transcription`, preservar branches do mapping, usar `tether_quote` estruturado, absorver DALL-E metadata, `context_scopes_v2`, `blocked_urls`. Raw atual tem 131 transcripts voice ignorados | Alto | Alto — destrava conteúdo voice + branches + tether_quote | — |
| 30 | [x] | **ChatGPT capture follow-up** | ~~Teste vivo do reconciler~~. **Resolvido 23/abr/2026**: validação rodada via captura incremental (`--since last`): `added=1, updated=1, copied=1160, preserved_missing=0, warnings=0`. Mecânica end-to-end validada. Gate pra deletes liberado | — | — | — |
| 31 | [ ] | **ChatGPT capture follow-up** | Deletar chats antigos no servidor (gradual) após #30 validado ✅. Próxima captura (`--since last`) deve mostrar deletados em `preserved_missing` | Baixo | Alto — libera bloat do servidor | — |
| 35 | [x] | **ChatGPT capture follow-up** | ~~Modo incremental + default~~. **Entregue 23/abr/2026**: auto-detecção (tem raw anterior → incremental; não tem → brute force). Flag `--full` força rebuild pra sanity check periódico. Automação launchd/cron fora de escopo (prioridades maiores) | — | — | — |
| 32 | [x] | **ChatGPT capture follow-up** | ~~Investigar 14 convs não-fetched (1.2%)~~. **Resolvido 23/abr/2026**: bug na discovery. `/shared_conversations` retorna dois IDs (`id`=share_id, `conversation_id`=real), código usava o errado → 14 share_ids viravam "fantasmas" (404 em `/conversation/{id}`). Fix em `api_client.py::list_shared` via helper `_meta_from_shared_item`. Discovery pós-fix: 1161 (era 1175). Zero conversas perdidas — os 14 conversation_ids reais já estavam nos 1161 fetched. Também salvou `discovery_ids.json` no output pra diffs futuros | — | — | — |
| 33 | [ ] | **ChatGPT capture follow-up** | Integração pipeline (novo spec) — schema/unified/DuckDB hoje lê `data/raw/ChatGPT Data Mar 27 2026/` (bookmarklet JS antigo). Decidir: substituir source, rodar em paralelo via novo parquet, ou migrar incremental | Alto | Alto — substitui fonte ChatGPT no banco | #29 |
| 34 | [ ] | **ChatGPT capture follow-up** | Voice DOM pass: decidir se `dom_voice.py::capture_voice_dom` vira código morto (redundante — transcript já vem no raw) ou fica como fallback teórico. `detect_voice_candidates` (heurística) permanece | Baixo | Baixo | — |
| 36 | [x] | **ChatGPT capture follow-up** | ~~Download de assets pre-delete~~. **Resolvido 23/abr/2026**: endpoint descoberto via probe DevTools → `GET /backend-api/files/download/{file_id}` retorna `{download_url}` com presigned URL (ts+sig). Funciona pros dois formatos (`sediment://file_XXX` e `file-service://file-XXX`). Módulo `src/extractors/chatgpt/asset_downloader.py` + `scripts/chatgpt-download-assets.py`. Taxa final: **547/555 (98.6%)**. **8 irrecuperáveis confirmados via inspeção manual na UI**: 6 páginas de PDF cujo parent foi deletado server-side ("This file is no longer available"), 1 DALL-E em conv que a UI já não carrega ("Unable to load conversation"), 1 screenshot user cujo servidor responde com spinner perpétuo. Perda server-side, não limitação do extractor | — | — | — |
| 37 | [x] | **Claude.ai extractor proprietário** | ~~Construir src/extractors/claude_ai/~~. **Entregue 24/abr/2026** em 1 sessão: 6 módulos (auth + api_client + discovery + fetcher + asset_downloader + orchestrator) + 3 scripts (login, export, download-assets). Full run: 828 convs + 83 projects em 4m14s, 2.091/2.362 assets baixados (271 blobs não-baixáveis esperados), ZERO erros. Raw em `data/raw/Claude Data 2026-04-24T11-28/` (307MB). Descobertas: servidor tem 546 project docs (vs 527 export, 23M chars de sources textuais), 239 project files (imagens), 2.091 total imagens vs 1.530 estimadas (+37%). Endpoints: `/api/organizations/{org}/...` pra convs/projects, `/api/{org}/files/{uuid}/{preview\|thumbnail}` pra binários. `file_kind='document'` usa `/thumbnail` (capa PDF), `blob` não-baixável. Memory: `project_claude_ai_extractor_unlocked` atualizada | — | — | — |
| 38 | [ ] | **Claude Code image extraction** | Parser enrichment pra extrair image blocks base64 inline do JSONL (campo `content[].source.data`). Varredura amostral: 445 image blocks em 5 sessões = milhares no total. `~/.claude/image-cache/` é UI disposable, não authoritative. Também vale extrair `message.usage` (tokens), `gitBranch`, `cwd`, `permissionMode`. **Postergado em favor de #37 pra não contaminar foco.** Memory: `project_claude_code_future_work` | Medio (0.5-1d) | Alto | Após #37 |
| 39 | [x] | **ChatGPT project sources capturados** | ~~Baixar knowledge files de projects~~. **Entregue 24/abr/2026**: endpoint descoberto via probe — `GET /backend-api/gizmos/{pid}` já retorna campo top-level `files: [...]`, e `GET /backend-api/files/download/{file_id}?gizmo_id={pid}` libera download (sem `?gizmo_id` dá permission_error). Modulo `src/extractors/chatgpt/project_sources.py` + `scripts/chatgpt-download-project-sources.py`. Resultado: **93 files em 17 projects (64.3MB)** — 40 md + 16 py + 14 pdf + 12 video + 5 png + 3 csv + 2 css + 1 epub. Salvo em `data/raw/ChatGPT Data <date>/project_sources/{pid}/`. Zero erros | — | — | — |
| 40 | [ ] | **Claude.ai reconciler** | `src/reconcilers/claude_ai.py` com padrão `build_plan` (mesmo do ChatGPT). Preserva convs deletadas no servidor como `preserved_missing`, merge por `updated_at` do servidor + enrichment local `_*`. Excluir campos operacionais da comparação semântica (ver memory `project_reconcilers_enrichment_propagation`). Habilita delete de chats antigos no servidor sem perder histórico local | Medio (1d) | Alto | #37 feito |
| 41 | [ ] | **Claude.ai parser rewrite** | Reescrever `src/parsers/claude_ai.py` pra consumir raw novo de `data/raw/Claude Data <date>/conversations/*.json` + `projects/*.json`. Extrair: **thinking** (7k+ blocks), **tool_use/result** (16k+, incluindo MCPs via `integration_name`/`mcp_server_url`/`is_mcp_app`), **attachments.extracted_content** (1.8k+), **project docs com content** (23M chars em 546 docs), **branches** (`parent_message_uuid` + `current_leaf_message_uuid`), **citations** em text blocks, **summary** por conv (auto-gerado), **model** por conv, **settings** por conv (features flags), timestamps por block (latência). Schema bump necessário em `Message` (tool_use_name, citations) e provavelmente nova tabela `project_docs` | Alto (2-3d) | **Critico** — destrava 80% do conteúdo hoje descartado | #37 feito |
| 42 | [ ] | **Claude.ai integração pipeline** | Substituir ou paralelizar no `run_pipeline.py`/DuckDB: novo parser (#41) consome raw novo, parser antigo fica como legado/fallback. Atualizar `src/schema/models.py` pra novos campos. Reparsear em paralelo, comparar contagens, mudar fonte autoritativa | Alto | Alto | #40 + #41 |
| 43 | [x] | **Gemini extractor proprietário (API batchexecute)** | ~~Reescrever do scraper DOM pra API~~. **Entregue 24/abr/2026** via probe `batchexecute` (rpcids `MaZiqc` list + `hNvQHb` fetch). Resultado: **80 convs (47+33) + 226 imagens (137+89) + 46MB em ~7min total**, 1 erro apenas. Multi-conta via profiles `.storage/gemini-profile-{N}/`. Incremental via `created_at_secs` match. Assets como URLs `lh3.googleusercontent.com/gg/...` presigned. 6 módulos em `src/extractors/gemini/` + 3 scripts CLI. Fecha captura Gemini | — | — | — |
| 44 | [x] | **NotebookLM extractor COMPLETO (9 tipos de outputs)** | ~~Mapear todos os tipos de outputs gerativos~~. **Entregue 24/abr/2026 22:30**: 9 tipos identificados via probe headful + análise gArtLc — Audio (1), Blog/Report (2), Video (3), Flashcards/Quiz (4), Data Table (7), Slide Deck (8 PDF+PPTX), Infographic (9), Mind Map (inline cFji9). Reconciler v2 com FEATURES_VERSION + build_plan. Resultado: 1.874 arquivos em 2 contas, 0 erros. Memory `project_notebooklm_complete`. Pendente apenas parser/pipeline | — | — | — |
| 45 | [x] | **Reconcilers extractors novos** (ChatGPT, Claude.ai, NotebookLM) | ~~Padrão `build_plan` com preserved_missing + FEATURES_VERSION~~. **Entregue 24/abr/2026**: 3 reconcilers em `src/reconcilers/` validados com testes de idempotência (`add → copy`), `--full`, `--refetch-features`, `preserved_missing`. Padrão pronto pra ser replicado em Gemini/Qwen/DeepSeek/Perplexity (#46) | — | — | — |
| 46 | [ ] | **Reconcilers Gemini/Qwen/DeepSeek/Perplexity** | Aplicar padrão `build_plan` aos 4 extractors restantes. Cada um ~30min seguindo `src/reconcilers/notebooklm.py` ou `claude_ai.py` como referência | Medio (2-3h) | Alto — habilita captura incremental segura nos 4 | #45 feito |
| 47 | [ ] | **Parsers novos pros raws novos (família)** | Parser rewrite consumindo raw novo de cada plataforma e populando `data/unified/`. Plataformas: ChatGPT (#29), Claude.ai (#41), NotebookLM (novo #44), Gemini, Qwen. Cada um destrava conteúdo rico (artifacts, Canvas, Deep Research, Mind Maps, etc) hoje descartado | Alto (2-3 semanas total) | **Crítico** — destrava análise empírica do conteúdo capturado pelos extractors novos | #46 + #45 |
| 48 | [x] | **Padronização artifacts/canvas/deep_research** | ~~Extractors emitirem artefatos como arquivos separados~~. **Entregue 24/abr/2026**: Claude.ai 1.117 artifacts, ChatGPT 29 Canvas + 117 patches + 54 Deep Research, Gemini 35 Deep Research. Cada extractor tem flag `--artifacts-only` pra extrair sem re-baixar. Memory `project_notebooklm_complete` cobre o NotebookLM equivalente | — | — | — |
| 49 | [ ] | **Boundary extractor↔analysis** | Quando migração fechar (todos extractors no projeto irmão + parser/merge entregando parquet final), formalizar fronteira via DVC. 3 decisões a fechar: (a) mesmo Drive remote com namespaces `extractor/` e `analysis/`, (b) snapshot por data vs ponteiro mutável — em aberto, (c) smoke test no boundary antes de promover (linhas/colunas/dtypes/nulls). Bonus: `data/unified/SCHEMA.md` versionado aqui como contrato anti-drift. Memory: `project_dvc_boundary_extractor_to_analysis` | Medio | Alto — destrava migração consumer-only | #46 + #47 (no irmão) |

**Como atualizar:** ao concluir, marcar `[x]` na tabela E mover o detalhe pra secao "Concluido" mais abaixo. Ao descobrir novo item, adicionar no final com `#<proximo numero>` preservando o agrupamento por area.

---


## Concluido

### Pipeline de dados (Fases 1 + 2)

- [x] 7 parsers web: ChatGPT, Claude.ai, DeepSeek, Qwen, Perplexity, Gemini, NotebookLM
- [x] 3 parsers CLI: Claude Code, Codex, Gemini CLI
- [x] Subagents Claude Code com `interaction_type` (human_ai/ai_ai) e `parent_session_id`
- [x] Schema: Conversation, Message, ToolEvent, ConversationProject
- [x] Merge com deduplicacao por conversation_id, message_id, event_id
- [x] Copia incremental de dados CLI live (`scripts/copy_cli_data.py`)
- [x] Pipeline orquestrado (`scripts/run_pipeline.py`) com error handling por parser
- [x] 153 testes (16 arquivos), 2 code reviews completos
- [x] DuckDB como camada de consulta sobre parquets

### Enriquecimento Fase 1

- [x] Projetos Claude.ai: 82 projetos, 385 conversas linkadas
- [x] Projetos ChatGPT: 48 projetos nativos, 1.042 conversas linkadas
- [x] ConversationProject unificado: 1.509 links cross-plataforma
- [x] NotebookLM: 144 guides + 1.306 sources
- [x] Tabelas auxiliares ChatGPT: DALL-E (17 geracoes) + Files (1.133 arquivos)
- [x] URLs em todas as conversas (2.649/2.651)
- [x] word_count em todas as mensagens

### EDA (notebooks/eda/: 08, 09, 14) e qualitizing (notebooks/qualitizing/: 10, 11)

- [x] Streamgraph de atividade por fonte (14, atualizado com 10 fontes)
- [x] EDA cross-plataforma: temporal, comparative prompting (863 pares) (08)
- [x] 10 padroes analiticos (09)
- [x] Arqueologia tematica: 14 temas, genealogia 24/mai-3/jun (10)
- [x] Grafo genealogico conceitual (11)
- [x] Inventarios por fonte originais movidos pra `notebooks/archive/poc-exploration-data/eda/` (liam JSON raw, substituidos pelo data-profile)
- [x] Feature engineering episode-id movido pra `notebooks/archive/poc-exploration-data/feature-engineering/`

### ChatGPT Python capture (23/abr/2026) — suite ETL completa

- [x] Port Python do bookmarklet `Siamsnus/GPT2Claude-Migration-Kit` — entregue em `src/extractors/chatgpt/`
- [x] Módulos: `auth.py`, `api_client.py`, `discovery.py`, `fetcher.py`, `dom_voice.py`, `orchestrator.py`, `models.py`
- [x] Reconciler (`src/reconcilers/chatgpt.py`) com `build_plan` + `run_reconciliation` + validação anti-drop
- [x] 3 scripts CLI: `chatgpt-login.py`, `chatgpt-export.py`, `chatgpt-reconcile.py`
- [x] 44 testes (api_client 16 + discovery 2 + dom_voice 6 + fetcher 3 + models 6 + orchestrator 1 + reconciler 10)
- [x] Captura real em 23/abr/2026: 1161/1175 convs (98.8%), 113MB raw completo, 30min
- [x] 4 gaps de produção descobertos + fixados ao vivo: Bearer token via `/api/auth/session`, Cloudflare `--disable-blink-features=AutomationControlled`, More dropdown Radix via `locator().click()`, batch endpoint retorna list direto
- [x] Bonus: raw contém `audio_transcription` completo (131 parts em 9 convs voice) — parser atual descarta, memory atualizada
- [x] Saída: `data/raw/ChatGPT Data 2026-04-23/` (raw + memories + instructions) e `data/merged/ChatGPT/2026-04-23/` (pós reconcile, added=1161)
- [x] Follow-ups registrados em `docs/superpowers/plans/2026-04-23-chatgpt-python-capture-followups.md`

### USP/MBA provas workflow (24/abr/2026)

- [x] Script `scripts/generate_usp_provas_md.py` — gera mds de prova a partir de chats claude_ai + gabarito oficial USP quando disponível
- [x] 3 mds PREMIUM (Fundamentos+Python, Clustering I, Clustering II) com texto oficial USP + quote do chat
- [x] 12 mds CHAT_BASED (enunciado + resposta do Claude + racional) cobrindo as outras provas
- [x] 24 imagens webp preview distribuídas em `<aula>/tests/attachments/` dos 8 aulas com visuais
- [x] Descoberta de chat híbrido `889185f8...` (19/11/2025) via heurística `count("assinale") >= 3` — cobriu 2 avaliações oficiais distintas (Fund+Python + Clustering I)
- [x] Correção de Regressão I (chat `ee1df088...`) — era classificada como "parcial/interrompida" no doc antigo, na verdade é prova completa de 10 Q's
- [x] Doc: `docs/usp-mba-provas-workflow.md` — spec completo do pipeline, como adicionar prova nova, heurística de descoberta
- [x] Vault externo `/Users/mosx/Desktop/Data Science & Analytics/` atualizado: CLAUDE.md + memory `project_provas_workflow.md` + `classes/curso-ds-stats-provas-linkagem.md` apontam pra este projeto
- [x] 15 mds distribuídos em `<aula>/tests/` das aulas correspondentes (ao lado de `tests.md` oficial do vault, sem sobrescrever)
- [ ] Pendente: Multinível II (14/04/2026) — prova ainda não feita. Quando Marlon fizer, rodar o script com nova entrada

### Data-profile (notebooks/data-profile/)

- [x] Template padronizado com 15 secoes (`_template.qmd` + `_style.css`)
- [x] Modulo compartilhado `src/notebook_config.py` (COLORS, LABELS, TYPES)
- [x] 18 notebooks: 1 geral + 3 por tipo (web-chat, web-rag, cli) + 9 por ferramenta + 5 por subconta
- [x] Tipos: web-chat (6 fontes), web-rag (NotebookLM), cli (3 fontes)
- [x] Subcontas: Gemini (pessoal, trabalho), NotebookLM (hello, marloon, more-design)

### Documentacao

- [x] `docs/pipeline-overview.md` — como funciona o pipeline, pra nao-tecnicos
- [x] `docs/research/inventario-fontes.md` — detalhes de cada fonte, excecoes, mapeamentos
- [x] `docs/research/fundamentacao-teorica.md` — CA, HAI, autoetnografia
- [x] `docs/research/timezone-fix-historico.md` (13/abr) — correcao do TZ em todos os parsers + patch especifico gemini acc-1 (+03:00 → -03:00) + Fix 2: CC orphan subagents parser (+352 stubs human_ai, +1.723 subagents ai_ai, berço do post LinkedIn recuperado). Total dataset: 4.316 sessões CC (era 2.241). Identificar stubs via `title LIKE '[orphan parent%'`. Detectado no resgate narrativo do 25/fev (post LinkedIn /insights)

---

## Pendente — Enrichment

Dois tipos de enrichment com arquiteturas diferentes:

**Algoritmico** (recalculavel, roda no pipeline pos-merge):
- [x] **episode_id** — linkar os 863 pares de comparative prompting. Mesmo prompt enviado a multiplas plataformas no mesmo dia. Deteccao via rapidfuzz (>=70% similaridade, msgs user >20 chars). Pares mais frequentes: ChatGPT x Claude.ai (184), ChatGPT x Qwen (111), DeepSeek x ChatGPT (102). Analise no notebook 08.
  - [ ] Calibrar threshold (validar amostra 70-80%)
  - [ ] Rodar validate_episode_window.py e definir offset ideal
  - [ ] Integrar no run_pipeline.py

**Curado** (decisao humana, persiste em `data/curated/`, NUNCA sobrescrito pelo pipeline):
- [ ] **topic_id** — agrupar conversas que sao continuacao do mesmo assunto em chats diferentes. Hipotese: fragmentacao por limite de contexto — usuario copia trecho final pra novo chat. Detectavel via: mesmo tema no titulo + criacao sequencial + primeiro prompt contem trecho de resposta anterior. Nota: Claude Code com 1M de contexto mudou essa dinamica — comparar pre e pos.
- [x] **project_group — rodada 1** — 34 groups cross-plataforma mapeados manualmente a partir de 5 fontes (Claude.ai, ChatGPT, Claude Code, Codex, Gemini CLI). 166 mapeamentos individuais. Cobertura de project_group: 60.8% (1.944 de 3.198 conversas human_ai). Notebook: `notebooks/enrichment/04-project-enrichment.qmd`. Doc: `docs/research/project-enrichment-process.md`.
- [x] **project_group — rodada 2 (completa, 39 groups dissecados)** — dissecacao de groups + normalizacao de vocabulario. 154 topics no vocabulario unificado (topics + secondaries usam o mesmo vocabulario controlado). 26 merges de duplicatas, 28 secondaries promovidos a topics, 0 orfaos. 5 sessoes (02-05/abr/2026). Notebook: `notebooks/enrichment/05-project-enrichment-v2.qmd`. Doc de processo: `docs/research/processo-dissecacao-topics.md`.
- [x] **Diagnostico da taxonomia + modelo V3** — 16 topic_types e 13 group_types colapsavam 6 dimensoes em 1 coluna. Modelo V3 proposto: Area → Domain → Codes com codebook hierarquico. 4 naturezas de domain (projeto, assunto, area, atividade). Codes finos por conversa, codes amplos derivados do codebook. Diagnostico: `docs/research/diagnostico-taxonomia-topics.md`. Brainstorm visual: `notebooks/enrichment/07-ontology-brainstorm.qmd`.
- [ ] **Consolidar modelo V3** — reclassificar 152 topics como domains com natureza. Separar os que viram codes (dev, documentation, UX Research). Montar hierarquia parent/child. Definir areas topo. Iniciar codebook (amplos primeiro, finos depois).
- [x] **Modelo de granularidade assimetrica (alternativa ao V3)** — abandona simetria forcada (Area→Domain→Code). Reconhece que projetos e temas tem formas diferentes: cada `project_group` recebe um *modo* (`atomico`, `atomico+fases`, `balde`). Atomicos sao a entidade. Atomico+fases tem fases internas (drill-down). Baldes (Studies, Portfolio, Personal, Work and Jobs, Estatistica e Teoria) decompoem em entidades = topics primarios. **8 mecanismos de override**: `entity_rename` (merge de entidades), `forced_sub` (forca sub mesmo em atomico), `topic_promote` (promove topic cross-group pra (entity, sub)), `topic_promote_subsub` (promove topic pra (entity, sub, sub_sub) — preserva tracking 3 niveis), `entity_parent` (post-process: promove entidade ja consolidada a sub de outra), `forced_chain` (cadeia 3-niveis fixa pra um PG inteiro), `conv_pg_override` (remapeia PG por conversation_id), `conv_topic_override` (sobrescreve primary topic por conversa). Suporta hierarquia de 4 niveis. Inversao do Sankey (PG→sub_sub→sub→entity) coincide com granularidade crescente: do mais perto do chat (esquerda) ao container final (direita). Notebook: `notebooks/enrichment/13-entidades-assimetricas.qmd` (6 Sankeys + phantoms anchorando colunas Plotly).
- [x] **Categorizacao final cross-projeto (sessoes 7-8/abr/2026)** — modelo aplicado em ~3000 convs com ~250 overrides curados. Top-level entities (PINNED_TOP): Financeiro, Disk Cleanup, Academic Studies (ESPM+USP-DS), Academics, Youtube_Gemini Skill, obsidian-e2e, Indrive Try, Heatmap, Ernesto, GT Mixed Analysis, Briefing, Goomer, CV & LinkedIn / SENAC Teaching / Job Search (Job-seeking projects), Dasa, Meiuca, More_Smiles, Eduzz NPS, DataLab GAS. Outras entidades grandes: Open Source Projects, Notion Projects, Outros Projetos, Research Methods & Tools (17 metodologias), Areas de Interesse (10 temas), Statistics and Theories (~12 topicos), Design.
- [x] **Notebook 12 — duas setas** (`12-duas-setas.qmd`): Sankey 0 reaproveitado verbatim do nb 8 + Sankey 1 limpo (`project_group → entity` so primary, sem secondary). Narrativa literate programming sobre "juntar o agrupavel + desmembrar o desmembravel".
- [ ] **Limpar leaks de multi-membership** — convs em groups multi-membership (Estapar/Eduzz NPS/DataLab GAS/Sicredi) tem topics que nao pertencem ao group, causando subs/sub_subs "leakados" no Sankey 4-col. Workaround atual: snap reordena automaticamente. Fix definitivo: filtrar topics com whitelist por group OU separar por conversation_id no derive.
- [x] **Inventário completo — 3268/3268 human_ai categorizadas (nb 15)** — escopo total fechado em 2026-04-09. Inclui: 938 órfãs originais + 17 NotebookLM chats + 132 NotebookLM sem chat (via sources + trace temporal) + 5 recuperadas do "lixo" (incluindo `c915b705` = berço do Qualia Coding de mai/2025). **GT Lixo** criado (182 convs inaproveitáveis). **Bug topic_promote silencioso corrigido**: `conv_topic_override` tinha 6 topic values sem promote correspondente (Pre-GT Mixed Analysis, Sicredi - Desk Research, ACM+Repositories, Deepdive Mixed Analysis, Grounded Theory Memorando, Research Repository Genealogy) fazendo 37+ convs caírem em Empty silenciosamente. Fix: 6 entries adicionadas + cell de validação automática no nb. **Achado metodológico central**: títulos auto-gerados mentem sistematicamente — "Plotly Positron" era TQSA funil email, "Importar CSV Positron" era Cobranded, "Churn Storytelling" era Qualia Ecosystem, etc. Ver doc: `docs/research/metodologia-categorizacao-granularidade-assimetrica.md` (seções novas "A inversão pragmática", "Cinco dias de dissecação", "Leitura do outro lado"). Estado em memory: `project_nb15_state.md`.
- [ ] **Refatorar estrutura: sub_sub como topic primário (inversão pragmática)** — ao longo do nb 15 ficou claro que `sub_sub` é o topic funcional primário (é o rótulo que identifica o chat), enquanto `sub` virou agrupador e `entity` virou scaffolding/container. A hierarquia nominal (entity > sub > sub_sub) está invertida em relação à hierarquia lida. Estrutura de dados ainda reflete a hierarquia antiga — precisa ser refatorada antes da rodada 3 pra não herdar a confusão em novas camadas. Decisão: renomear colunas no derive ou inverter ordem na estrutura? Ver seção "A inversão pragmática" em `docs/research/metodologia-categorizacao-granularidade-assimetrica.md`.
- [ ] **Passada de codificacao (rodada 3)** — atribuir codes finos por conversa. Usar domains como gancho. Exportar parquets V3 finais (domain_hierarchy, codebook, conversation_domains, conversation_codes, conversation_quality). Depende da refatoração acima.
- [x] **Categorizar Claude.ai sem projeto** — coberto pelo nb 15 dissecação. Restam 74 claude_ai órfãs.

**Bugs:**
- [ ] **ChatGPT parser: voice mode não capturado** — conversas em voz aparecem como sequência de `[🖼 image]` placeholders sem texto útil. Gap identificado durante dissecação das órfãs (nb 15). 4 convs conhecidas com conteúdo manual em `data/curated/chatgpt_voice_manual_content.md`: `698cdc2a` (Quarto Reveal.js Slides), `698c9bf7` (Marlon of None blog origin — crucial!), `694e6d37` (Publicação UX refinaria dados), `69499a7b` (auto-análise trajetória). Fix: parser deveria extrair voice transcript do JSON export do ChatGPT.
- [x] **Claude Code parser: user messages ausentes em sessoes curtas** — Parser descartava user messages quando `content` era string direta (nao lista de blocos). Fix: 3 linhas em `src/parsers/claude_code.py`. Impacto: 238 sessoes human_ai corrigidas, 10.7k msgs recuperadas. Pipeline re-rodado, notebooks re-renderizados. Sessoes: 404 → 474 human_ai. Descoberto na dissecacao do group "Obsidian Qualia Coding, Obsidian Mirror Plugin".
- [x] **Parquets duplicados no merge acumulativo** — `src/merge.py` não deduplicava 4 tabelas (`conversation_projects`, `project_metadata`, `guides`, `sources`). Cada pipeline run acumulava duplicatas. Após 4 runs: tudo 4x inflado. Fix: adicionadas chaves de dedup compostas pra todas as 7 tabelas. Pipeline re-rodado + nb 05 re-gerado. Resultado: `conversation_projects` 5.708→1.427, `enriched_projects` 3.166→2.011 (0 duplicatas), `project_metadata` 328→82, `guides` 576→144, `sources` 5.224→1.306. Commit `0d1d1a9`.
  - **Sobreposição cp ↔ conversations.project** (ChatGPT): 1.042 convs existem em ambas tabelas com mesmo tag. Não é bug — é redundância de design (ChatGPT popula os dois lugares). Workaround de dedup nos notebooks continua válido. Decisão sobre fonte canônica pendente.

**Infra:**
- [ ] **Criar `data/curated/`** como diretorio protegido pra anotacoes humanas. Pipeline le de la e mergeia no unified, nunca apaga.
- [ ] **Passo de enrichment no pipeline** — pos-merge: (1) recalcular campos algoritmicos, (2) mergear anotacoes curadas de data/curated/ no unified.

## Pendente — Série canônica (notebooks/main/)

Notebooks canônicos que substituirão progressivamente os docs estáticos e notebooks experimentais:

- [x] **00-genese** — mapa de evidências: sementes (3 gestos precursores), enquadramento co-construído, posicionamento na literatura, insight recursivo
- [x] **01-coleta-e-extracao** — desafio, cronologia da coleta (26-30/mar), fonte por fonte com detalhes, o que se perdeu, resultado
- [ ] **02-padronizacao** — como cada parser transforma o formato proprietário num schema unificado (detalhes técnicos que saíram do 01)
- [ ] **03-categorizacao** — enrichment, project_groups, topics, entity hierarchy, Sankey como método, granularidade assimétrica
- [ ] **00-home** — índice narrativo da série (ajustar quando a série tomar forma)

Draft de reestruturação: `notebooks/main/01-coleta-e-extracao-v2-draft.md` (comparação v1/v2, decisões de design).

## Pendente — EDA com dados CLI

Data-profile cobre profiling descritivo de todas as fontes (incluindo CLIs). Analises interpretativas pendentes:

- [x] Streamgraph atualizado com 10 fontes (notebook 14)
- [x] Profiling de tools, tokens, thinking, subagents por fonte (data-profile)
- [ ] Analise de subagents: padroes de delegacao AI-AI, modelos usados (opus vs haiku vs sonnet), profundidade de nesting, tipos de trabalho delegado
- [ ] Comparative prompting expandido — incluir CLIs na deteccao

## Pendente — Cruzamento temporal

- [ ] Sobrepor timeline do Archaeologist (392 projetos, 21 anos) com conversas AI e commits Qualia (612 backdated). Tres camadas temporais: Archaeologist (2003-2022) + parsers AI (2022-2026) + Qualia repo (2024-2026). Cruzamento previsto no `genealogia-intelectual-briefing.md` do Archaeologist, nao executado.

## Pendente — Sistema de ingestao continua

Hoje a base cresce por re-runs do pipeline com novos exports. O objetivo e ter formas praticas de alimentar a base ao longo do tempo, por fonte.

### Fontes web — coleta sob demanda

Cada plataforma web tem um mecanismo diferente de coleta. O ideal e ter um script/artefato por fonte que, dado um input minimo (URL, data range, ou lista de IDs), coleta os dados novos e alimenta o pipeline.

| Fonte | Mecanismo atual | Ideal futuro |
|---|---|---|
| Claude.ai | Export manual por data range (testado, funciona) | Script que recebe data range, baixa JSON, roda parser |
| ChatGPT | **Suite Python ETL (23/abr/2026)** — `scripts/chatgpt-export.py` captura completa via API interna + DOM; `scripts/chatgpt-reconcile.py` merge entre runs | ✅ Entregue. Padrão replicável pra outras fontes web |
| Qwen | Export manual JSON | Parser detecta quais conversas sao novas vs existentes |
| DeepSeek | Export manual JSON | Idem |
| Perplexity | Export manual JSON | Idem |
| Gemini | Scraper Playwright (nao tem export nativo) | Re-rodar scraper pra periodo especifico |
| NotebookLM | Script Playwright (ja automatizado) | Ja funciona — rodar pra notebooks novos |

### Fontes CLI — coleta automatica

CLIs ja tem copia incremental (`scripts/copy_cli_data.py`). Dados ficam na maquina, copia so traz o novo. Se deletar do home pra liberar espaco, unified preserva.

| Fonte | Mecanismo | Nota |
|---|---|---|
| Claude Code | copy_cli_data.py (incremental) | Snapshot preserva mesmo se deletar ~/.claude |
| Codex | copy_cli_data.py (incremental) | Idem |
| Gemini CLI | copy_cli_data.py (incremental) | Idem |

**Oportunidade: automatizar copia CLI** — hoje `copy_cli_data.py` roda manualmente antes do pipeline. Entre runs, dados ficam desatualizados (ex: 14 dias de gap observado em abr/2026, ~3.8k sessoes live vs ~4k copiadas). Opcoes: (1) hook do Claude Code que roda o script no inicio de cada sessao, (2) cron job (ex: diario), (3) launchd/plist no macOS. Beneficio: base sempre atualizada sem intervencao manual. Risco baixo — script ja e incremental e nunca deleta.

### Fontes manuais — parsers dedicados

Arquivos resgatados do filesystem em 31/mar/2026. Inventario completo em `docs/research/inventario-txt-filesystem.md` (67 arquivos analisados, 29 unicos copiados). Dados em `data/raw/Manual Saves/` organizados por formato.

**Formato A — Clippings Obsidian** (`data/raw/Manual Saves/clippings-obsidian/`, 21 arquivos):
- [x] Inventariar e copiar pro projeto
- [x] **Parser `clippings_obsidian.py`** — ler frontmatter YAML (source URL, created, author) + separar turnos do corpo markdown. 20 ChatGPT novos (18 no gap jul-set/2025) + 1 Claude.ai ja integrado. Cada arquivo = 1 conversa. `conversation_id` extraivel da URL no campo `source`. Output: conversations + messages parquet.

**Formato B — Copypaste de chats web** (`data/raw/Manual Saves/copypaste-web/`, 5 arquivos):
- [x] Inventariar e copiar pro projeto
- [x] **Parser `copypaste_web.py`** — heuristica pra separar turnos por fonte (marcadores tipo "ChatGPT said:", blocos de codigo, etc). 5 arquivos de dez/2025: CLAUDE.txt, GPT.txt, GEMINI-hello.txt, GEMINI-marlooon.txt, QWEEN.txt. Episodio de comparative prompting (clustering WhatsApp). Sem URL, sem timestamp por msg — data do filesystem como referencia.

**Formato C — Terminal Claude Code** (`data/raw/Manual Saves/terminal-claude-code/`, 3 arquivos):
- [x] Inventariar e copiar pro projeto
- [x] **Parser `terminal_claude_code.py`** — extrair turnos do formato renderizado do terminal (header com versao/dir, blocos de tool use, respostas). 3 sessoes pre-pipeline (fev/2026) cujo JSONL original foi perdido. Sem timestamps por msg — data do nome do arquivo.

**Integrar no pipeline:**
- [x] Registrar os 3 parsers em `run_pipeline.py`
- [x] Testes pra cada parser
- [x] Merge no unified com dedup (clippings do Claude.ai #47 ja existe — dedup por conversation_id)

**Reutilizavel:** os parsers suportam novos arquivos nos mesmos formatos. Se o usuario salvar mais clippings ou copypaste no futuro, basta colocar em `data/raw/Manual Saves/` e re-rodar o pipeline.

### Infra de ingestao

- [x] **Deteccao de novidade nos parsers CLI** — `scripts/ingest_cli.py` (18/abr/2026) processa so arquivos CLI novos/atualizados com UPSERT write-once. Parsers CLI ganharam `parse_files()`. `data/curated/` nao e tocado (so `pending_categorization.csv` e regenerado). Web segue brute force.
- [x] **Deteccao de novidade nos parsers web (Claude.ai)** — `scripts/ingest_web_claude.py` (18/abr/2026). `ClaudeAIParser` ganhou `parse_files()`. Padrao igual ao CLI: parse so do export passado + `upsert_unified` por conversation_id. Primeira execucao: Batch 0000 (997 → 1.005 convs, +8 novas, 7 updated_at reescritos, 990 convs fora do batch intactas). Pasta renomeada pra `data/raw/Claude Data Apr 18 2026/`.
- [ ] **Estender incremental web pra outras fontes** — mesmo padrao de `ingest_web_claude.py` pra Gemini, Qwen, DeepSeek, Perplexity, NotebookLM. Cada uma tem formato proprio de export — pode virar script por fonte ou um generico com adapters. **ChatGPT já tem caminho próprio via `src/extractors/chatgpt/` + reconciler (23/abr/2026).**

- [ ] **Follow-ups do ChatGPT Python capture** — ver `docs/superpowers/plans/2026-04-23-chatgpt-python-capture-followups.md`. Em ordem:
  1. Teste vivo do reconciler — criar 1 chat novo + atualizar 1 chat antigo, rodar captura #2, validar `added=1, updated=1, copied≈1160, preserved_missing=0`. Gate pra começar deletes.
  2. Deletar no servidor gradual após validar (1) — captura seguinte deve mostrar IDs em `preserved_missing`
  3. Investigar os 14 convs não-fetched (1.2%): diff discovery vs fetched, tentar fetch single, classificar como ghost IDs ou erro transiente
  4. **Parser rewrite** (novo spec) — atualizar `src/parsers/chatgpt.py` pra absorver `audio_transcription` (parts como dicts, não string), branches do mapping, `tether_quote` estruturado, DALL-E metadata, `context_scopes_v2`, `blocked_urls`
  5. **Integração pipeline** (novo spec) — schema/unified/DuckDB hoje lê `data/raw/ChatGPT Data Mar 27 2026/` (bookmarklet JS antigo). Decidir substituir source ou rodar em paralelo
  6. Voice DOM pass: decidir se `dom_voice.py::capture_voice_dom` vira código morto (redundante — transcript já vem no raw) ou fica como fallback. `detect_voice_candidates` continua útil como heurística
- [ ] **Tratar projects.json + memories.json no fluxo incremental** — `ingest_web_claude.py` hoje so toca `conversations/messages`. `projects.json` e `memories.json` ainda dependem do `run_pipeline.py` brute force. Decidir estrategia de upsert pra `claude_ai_project_metadata.parquet` e inventar tabela pra memories (nao existe ainda no schema).
- [ ] **Refatorar claude_ai no `run_pipeline.py`** — hoje tem hardcode das pastas Mar 26 + Mar 30 (`scripts/run_pipeline.py:97-122`). Generalizar pra iterar sobre todas as `data/raw/Claude Data */` em ordem cronologica, senao cada novo export exige edicao manual. Prioridade baixa se o fluxo padrao for sempre `ingest_web_claude.py` (brute force vira so fallback).
- [ ] **Script de ingestao por URL** — dado uma URL de chat (ex: claude.ai/chat/uuid), abrir navegador via Playwright, exportar a conversa, e alimentar o pipeline. Candidato pra Claude.ai e ChatGPT.
- [ ] **Versionamento de dados** — snapshot versionado do unified. Hoje o merge acumula mas nao ha historico de quando cada dado entrou. Considerar: timestamp de ingestao por registro, git tag por run, ou DVC.
- [ ] **Tratar conversas atualizadas entre runs** — `copy_cli_data.py` ja distingue "novos" vs "atualizados" (sessao existente que ganhou mais msgs). Hoje o re-parse traz as msgs novas pro unified, mas o registro em `data/curated/` (project_group, topic, entity_hierarchy) continua apontando pra um snapshot antigo da conversa. Risco baixo pra CLI (sessoes tendem a ser one-shot), mas existe. Pendente: (1) decidir politica — re-categorizar ou anotar "data da categorizacao" e ignorar crescimento; (2) detectar no diff (msg_count subiu? ou max(created_at) das msgs da conv e > categorized_at?). Aplicavel tambem a web (usuario continua thread ja categorizada em novo export).
- [ ] **Fila de categorizacao pendente** — `data/curated/pending_categorization.csv` gerado em 18/abr/2026 apos ingestao CLI. Contem 4.030 conversas CLI sem entry em `enriched_projects` (maioria eh CC ai_ai subagents — 3.602, + 426 CC human_ai, + 2 Codex/Gemini CLI). Script de diff: `conversations WHERE source IN ('claude_code','codex','gemini_cli') AND conversation_id NOT IN enriched_projects.conversation_id`. Regenerar apos cada run do pipeline.

### Backup externo — PRIORIDADE ALTA

- [ ] **Estrategia de backup externo pra `data/curated/` e `data/raw/`** — todo `data/` eh gitignored. `data/curated/` contem trabalho humano irrecuperavel (horas/dias de classificacao dos nb 13-15: enriched_projects, conversation_topics, entity_hierarchy, topics_vocabulary). Hoje 1 `rm` acidental ou disco corrompido = tudo perdido. `data/raw/` tambem precisa backup pra permitir reparse futuro (ja aconteceu: timezone fix abr/2026). Definir: Time Machine ativo? rsync programado pra HD externo? S3/iCloud? Deadline: antes de investir mais horas em categorizacao.

---

## Fios soltos (ideias e achados pra revisitar)

Nao sao tarefas — sao anotacoes de coisas que surgiram no processo e podem virar algo.

- **Literate Programming** — conceito apresentado pelo Claude em 23/nov/2025 durante WhatsApp Wrangler. Knuth 1984 → Sweave → knitr → RMarkdown → Quarto. Nunca mais reapareceu nos chats mas e constitutivo do trabalho (este projeto e literate programming na pratica). Potencial ponte entre design e data science.
- **Export friction OpenAI** — achado etnografico: friccao extrema pra exportar dados, dark pattern, 87% dos dados invisiveis sem workaround. Documentado no diario.
- **2 DALL-E standalone sem URL** — imagens no zip do export OpenAI, nao abertas. Verificar se vale manter no dataset.
- **Projetos Claude.ai deletados** — "Second Brain" e "Heatmaps" deletados pelo usuario, "How to use Claude" e lixo. Permanecem no raw, ignorados no pipeline.
- **Subagents como fenomeno** — 98.7% das sessoes Claude Code usam delegacao. 1.767 sessoes AI-AI. Padrao de trabalho: humano decide, AI orquestra, subagents executam. Lente pra analise de agentividade e automacao.
- **Metodo invariante** — "desestruturado → pipeline → padroes → nomeacao" — mesmo gesto em todos os projetos (Archaeologist, Qualia, este). Possivel achado transversal.
- **episode_id sem janela: dois fenomenos** — sem restricao de dia encontra 2.503 pares (vs 894 com mesmo dia). Analise revela dois fenomenos distintos: (1) comparative prompting real (<24h, 979 pares, score mediano 93-98%) e (2) repeticao tematica (>7 dias, 1.399 pares, score mediano 73-77%). O bloco 3-12 meses (806 pares) e o maior e nao e AI shopping — sao temas recorrentes do usuario ao longo de meses. Decisao: manter janela temporal no episode_id. Dados brutos em `data/unified/episode_matches_no_window.parquet`. Repeticao tematica pode virar enrichment proprio (ex: `theme_recurrence_id`). Analise completa no notebook 13.
- **Claude Code Insights facets como enrichment** — `/insights` gerou 471 JSONs em `~/.claude/usage-data/facets/` com avaliacao AI-gerada (goal, outcome, friction, satisfaction). NAO e fonte nova — e camada de enrichment como enriched_projects. 206 matcham com unified (de 2.241 CC), 265 sao de OUTROS projetos (Qualia, dashboards trabalho) que nao estao no dataset. Achados: (1) AI como codificador qualitativo produz taxonomia instavel (bug_fix vs bug_fixing), (2) auto-avaliacao com vies (satisfaction inferida), (3) os 265 de fora expandiriam cobertura se parseados dos JSONLs. Lugar natural: `data/curated/insights_facets.parquet`, script simples (nao parser).
- **Cross-pollination entre plataformas** — ideia: rastrear como outputs de um chat viram inputs em outro (prompt reutilizado, resposta copiada como contexto, resultado de web que vira prompt em CLI, conteudo que entra em projects). Sinal de como o usuario "metaboliza" respostas de AI entre ferramentas. Complementa episode_id (que detecta o mesmo prompt) com a direcao do fluxo de conteudo.
- ~~**Notebooks antigos precisam revisao**~~ — resolvido: notebooks 00-07 e 12-13 movidos pra `notebooks/archive/poc-exploration-data/`. Substituidos pelo data-profile (18 notebooks com template padronizado lendo do unified).
- ~~**Merge acumulativo mantem dados antigos**~~ — resolvido em 22/abr (mapa de ataque #3). `keep="last"` + fix de scope do `before`. Fix de parser propaga automaticamente, sem precisar apagar `data/unified/` manualmente.

---

## Lacunas conhecidas nos dados (nao bloqueiam)

| Fonte | Lacuna | Impacto |
|---|---|---|
| DeepSeek | Attachments em 44 msgs nao extraidos | Baixo — texto principal preservado |
| Qwen | Token counts e reasoning_content nativos no raw | Medio — enriqueceria analise |
| Claude.ai | Model pode ser None no export | Baixo — campo extraido quando disponivel |
| Codex | Tokens absolutos nao disponiveis (so rate limits %) | Medio — sem analise de custo |
| ChatGPT | Gap mai-out/2025 no export Chrome | Medio — exports manuais MD compensam parcialmente |
| NotebookLM | 2 notebooks inacessiveis (compartilhados) | Baixo — 147/149 ok |
| Copilot/Bing | Dados permanentemente perdidos (retencao 90 dias) | Alto — irrecuperavel |
| Cursor IDE | Sessoes perdidas, 1 transcript sobreviveu | Alto — irrecuperavel |
| Gemini acc-1 | Parser scraper perdeu anexos em alguns turns 1 (caso conhecido: `pessoal_4673fe8a21201b6d` 25/fev — v5 do post LinkedIn com ~1.8k chars exportado como 39 chars) | Medio — conteudo real do prompt fica invisivel no dataset |
| Claude Code | **Mensagens intermediarias** de 352 sessoes orfas (13/jan-28/fev/2026) perdidas — JSONL raiz sumiu upstream. So first_prompt + stats + subagents recuperados (stub parent). Marcadas com `title LIKE '[orphan parent%'` | Medio — conteudo da conversa principal invisivel, mas contexto preservado |

---

## Base atual (13/abr/2026)

_Reprocessada apos fix de timezone (todos parsers → BRT naive, patch gemini acc-1)._

| Metrica | Valor |
|---|---|
| Fontes | 13 (10 originais + 3 manual saves) |
| Parsers | 13 (7 web + 3 CLI + 3 manual) |
| Conversas (human_ai) | 3.202 |
| Conversas (ai_ai / subagents) | 1.767 |
| Total conversas | 4.969 |
| Total mensagens | 161.307 |
| Total tool events | 80.627 |
| Projetos linkados | 130 (82 Claude.ai + 48 ChatGPT) |
| Periodo | dez/2022 - mar/2026 |
| Testes | 156 (16 arquivos) |
| Notebooks data-profile | 18 (1 template + 18 stubs) |
| Notebooks EDA | 3 (08, 09, 14) |
| Notebooks qualitizing | 2 (10, 11) |
