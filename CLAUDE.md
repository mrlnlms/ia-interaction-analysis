# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

> **⚠️ MIGRACAO COMPLETA (atualizado 2026-05-04):** este projeto (pai) virou
> **consumer read-only** dos dados canonicos do projeto irmao em
> `~/Desktop/multi-ai-session-data-extractor/` (filho). O filho eh a casa
> canonica completa de raw → merged → processed → unified, todos versionados
> via DVC em gdrive (cofre completo).
>
> **`data/processed/` e `data/unified/` aqui sao imports DVC do filho** —
> read-only. Nao rodar `dvc add` nesses paths aqui. Atualizar via
> `dvc update data/processed.dvc data/unified.dvc`.
>
> **`data/curated/`** continua sendo trabalho deste projeto (DVC tracked
> separado): topics, enriched_*, entity_hierarchy, generated_titles. Roda
> em cima do `data/unified/` importado.
>
> **`scripts/ingest_cli.py`** foi DEPRECADO (2026-05-04) — pipeline CLI
> roda no filho. Tudo de captura web tambem (chatgpt-export, gemini-export
> etc) — o codigo continua aqui por heranca mas trabalho NOVO deve ser
> feito no filho.
>
> Detalhes em `docs/dvc-runbook.md`. Memory
> `project_two_projects_split.md` tem a decisao arquitetural original.

## Project Overview

Estudo longitudinal N=1 de interacao humano-AI (~192k mensagens, dez/2022-mar/2026). Dados de 8 fontes (Claude.ai, ChatGPT, Qwen, DeepSeek, Perplexity, Gemini, NotebookLM + Claude Code pendente) sao parseados, padronizados em parquet e consultados via DuckDB. Analises em Quarto (.qmd) no Positron. Fundamentacao teorica em Conversation Analysis, Human-AI Interaction e autoethnografia.

## Commands

```bash
# Setup
python3 -m venv .venv && source .venv/bin/activate && pip install -e ".[dev]"

# Tests (172 testes, 19 arquivos)
pytest                           # todos
pytest tests/parsers/ -v         # so parsers (10 fontes)
pytest tests/test_db.py -v       # so DuckDB
pytest -k "test_name" -v         # um teste especifico

# Ingestao incremental CLI (uso diario, write-once por conversation_id)
python scripts/ingest_cli.py     # copy + parse incremental + upsert + fila pendente + resumo (+ backup DVC auto)

# Ingestao incremental web Claude.ai (quando chegar novo export)
PYTHONPATH=. python scripts/ingest_web_claude.py "data/raw/Claude Data <pasta-nova>"  # (+ backup DVC auto)

# Captura incremental ChatGPT (uso diario, ~3min. Descobre raw anterior automatico)
# Requer login previo: python scripts/chatgpt-login.py (1x ate expirar)
PYTHONPATH=. python scripts/chatgpt-export.py --no-voice-pass                        # 1. Captura (fetcha so novos/atualizados)
PYTHONPATH=. python scripts/chatgpt-reconcile.py "data/raw/ChatGPT Data <date>"      # 2. Merge historico (data/merged/ChatGPT/<date>/)
PYTHONPATH=. python scripts/chatgpt-download-assets.py "data/raw/ChatGPT Data <date>" # 3. Baixa imagens novas (skip se ja tem)
PYTHONPATH=. python scripts/chatgpt-download-project-sources.py "data/raw/ChatGPT Data <date>" # 4. Baixa knowledge files de projects (?gizmo_id obrigatorio)

# Captura incremental Gemini (uso diario, ~3-5min por conta)
# Login 1x por conta: python scripts/gemini-login.py --account {1|2}
PYTHONPATH=. python scripts/gemini-export.py --account 1          # 1. Lista + fetch via batchexecute API (substitui scraper DOM antigo)
PYTHONPATH=. python scripts/gemini-reconcile.py --account 1       # 2. Reconciler: build_plan, copia unchanged do merged anterior, preserva deletados
PYTHONPATH=. python scripts/gemini-download-assets.py --account 1  # 3. Baixa imagens (user uploads + model-generated)
# Idem --account 2. Incremental por default (compara created_at_secs com dump anterior), --full pra rebuild.

# Captura incremental Claude.ai (uso diario, ~4min)
# Login: python scripts/claude-login.py
PYTHONPATH=. python scripts/claude-export.py                       # 1. Captura incremental por updated_at (fetcha so novos/atualizados)
PYTHONPATH=. python scripts/claude-reconcile.py                    # 2. Reconciler convs+projects, preserved_missing
PYTHONPATH=. python scripts/claude-download-assets.py              # 3. Baixa imagens + extrai 1117+ artifacts (code/md/react/etc) como arquivos
# Flag --artifacts-only: pula download de binarios, so extrai artifacts

# Captura NotebookLM (uso diario, ~2min em re-run incremental, ~8min primeira vez)
# Login: python scripts/notebooklm-login.py --account {hello|marloon}
PYTHONPATH=. python scripts/notebooklm-export.py --account hello                       # 1. Default: lite-fetch detecta unchanged (3 RPCs/notebook) e copia, full so onde mudou
PYTHONPATH=. python scripts/notebooklm-export.py --account hello --notebook UUID       # 1b. Atualizar 1 notebook especifico (~46s, skip lite-fetch)
PYTHONPATH=. python scripts/notebooklm-export.py --account hello --full                # 1c. Forca full fetch de todos
PYTHONPATH=. python scripts/notebooklm-reconcile.py --account hello                    # 2. Reconciler com _eq_lenient (ignora timestamps volateis)
PYTHONPATH=. python scripts/notebooklm-download-assets.py --account hello              # 3. Baixa 9 tipos: audios, videos, slide decks (PDF+PPTX), text artifacts, notes, mind maps, source pages
# 9 tipos de outputs: 1=audio overview, 2=blog/report, 3=video overview, 4=flashcards/quiz, 7=data table, 8=slide deck, 9=infographic + mind map (cFji9 inline)
# Limitacao: abrir notebook na UI bumpa update_time → cai em full fetch desnecessariamente

# Reconcilers Qwen / DeepSeek / Perplexity (raws novos via extractors proprietarios)
PYTHONPATH=. python scripts/qwen-reconcile.py
PYTHONPATH=. python scripts/deepseek-reconcile.py
PYTHONPATH=. python scripts/perplexity-reconcile.py

# Pipeline completo brute force (reconstroi unified do zero — usar apos fix de parser)
python scripts/copy_cli_data.py  # copia incremental de dados CLI live → data/raw/
python scripts/run_pipeline.py   # roda todos os 10 parsers + merge (+ backup DVC auto)

# DVC — backup + versionamento no Google Drive (docs/dvc-runbook.md)
dvc push                         # upload deltas pro Drive (chamado automatico pelos scripts acima)
dvc pull                         # download do Drive (outra maquina / novo clone)
dvc status --cloud               # diff local vs cloud
# 1. Copy:   scripts/copy_cli_data.py → data/raw/ (CLI sources)
# 2. Parser: src/parsers/<fonte>.py   → data/processed/
# 3. Merge:  src/merge.py            → data/unified/
# 4. Query:  src/db.py               → DuckDB sobre parquets
```

**Incremental vs brute force:**
- `ingest_cli.py` = incremental CLI. So processa arquivos CLI novos/atualizados, faz UPSERT no unified (conversations/messages/events), regenera `data/curated/pending_categorization.csv`. Nao toca fontes web. Write-once: deletar arquivo de `data/raw/` nao propaga pro `data/unified/`. **Uso diario.**
- `ingest_web_claude.py` = incremental web Claude.ai. Recebe pasta de um export novo, parseia so aquele `conversations.json`, faz UPSERT no unified preservando todas as convs fora do export. Nao toca `projects.json`/`memories.json` (ficam com `run_pipeline.py`). **Uso: a cada novo export.**
- `run_pipeline.py` = brute force. Reparseia 100% de `data/raw/` e sobrescreve `data/unified/`. Usar apos fix de parser ou quando quiser reconstruir tudo. **Guardrail:** antes de rodar, fazer backup de `data/unified/` pra nao perder estado gerado por upserts.

## Architecture

```
Captura (src/extractors/)  → Raw API (data/raw/<source> Data <date>/)
                           → Reconcile (src/reconcilers/) → Merged (data/merged/<source>/<date>/)
Raw JSON (data/raw/) → Parser (src/parsers/) → Parquet (data/processed/)
                                              → Merge (src/merge.py) → Unified Parquet (data/unified/)
                                              → DuckDB (src/db.py) → SQL queries
                                              → QMD notebooks (notebooks/)
```

- **Schema:** `src/schema/models.py` — dataclasses (Conversation, Message, ToolEvent, ConversationProject) com conversao pra DataFrame. VALID_SOURCES: claude_ai, chatgpt, qwen, claude_code, deepseek, perplexity, gemini, notebooklm, codex, gemini_cli
- **Extractors proprietários (entregues abr/2026):** 7 plataformas com captura incremental via APIs internas. `src/extractors/{chatgpt,claude_ai,gemini,notebooklm,qwen,deepseek,perplexity}/` cada um com auth + api_client + discovery + fetcher + asset_downloader + orchestrator. Scripts em `scripts/{source}-{login,export,download-assets,reconcile}.py`. Saída em `data/raw/<Source> Data <date>/`. Especificidades:
  - **ChatGPT/Claude.ai/Gemini/Qwen/DeepSeek/Perplexity**: incremental automático via `update_time` do servidor (~segundos quando nada mudou)
  - **NotebookLM**: incremental via lite-fetch (3 RPCs/notebook detectam mudança antes do full fetch). 9 tipos de outputs mapeados (audio overview, video, slide deck PDF+PPTX, blog/report, flashcards, quiz, data table, infographic, mind map). Memory: `project_notebooklm_complete`.
  - **Claude.ai**: extrai 1117+ artifacts como arquivos separados (code/markdown/react/etc) via flag `--artifacts-only`
  - **ChatGPT**: extrai Canvas (29 textdocs + patches) + Deep Research (54 reports) como arquivos separados
  - **Gemini**: extrai Deep Research (35 reports) inline da árvore JSON
- **Reconcilers (7 plataformas):** `src/reconcilers/{chatgpt,claude_ai,gemini,notebooklm,qwen,deepseek,perplexity}.py` — merge entre raws de datas diferentes preservando histórico (convs deletadas no servidor ficam marcadas `preserved_missing`, unchanged copiadas, updated via timestamp ou hash). Saída em `data/merged/<Source>/<date>/`. Script: `scripts/{source}-reconcile.py`.
  - **Padrão `build_plan`:** comparar enrichment local (campos `_*`) + timestamp do servidor. NotebookLM usa `_eq_lenient` (compara conteúdo ignorando timestamps voláteis) porque o `update_time` do servidor mente. `FEATURES_VERSION` força refetch quando rpcid novo é adicionado. Operacionais (`_last_seen_in_server`) excluídos da comparação.
  - Suporte a `--full`, `--refetch-features <feat>`, `--previous-merged <path>`. Validados com idempotência (1ª run add, 2ª run copy).
- **Parsers:** herdam `src/parsers/base.py` (BaseParser). Um arquivo por fonte em `src/parsers/`. Fase 1 (7 parsers web) + Fase 2 (3 parsers CLI) + Fase 3 (3 parsers manual) = 13 parsers
- **DuckDB:** `src/db.py` (DuckDBManager) registra parquets como views, queries retornam DataFrames
- **Merge:** `src/merge.py` concatena parquets de `data/processed/` em `data/unified/`
- **Pipeline:** `scripts/run_pipeline.py` orquestra parsers + merge em sequencia
- **Copia CLI:** `scripts/copy_cli_data.py` copia incremental de dados live (~/.claude, ~/.codex, ~/.gemini) pra data/raw/

## Data Sources

### Fase 1 — Parsed e unificado (2.656 conversas, 45.023 msgs)

| Fonte | Localizacao | Conversas | Msgs | Periodo | Status |
|---|---|---|---|---|---|
| Claude.ai | `data/raw/Claude Data {Mar 26, Mar 30, Apr 18} 2026/` (304MB+) | 1.005 | 25.355 | nov/2024-abr/2026 | Parser completo + 82 projetos extraidos. Exports incrementais via `ingest_web_claude.py` |
| ChatGPT | `data/raw/ChatGPT Data Mar 27 2026/` (281MB) | 1.167 | 16.918 | dez/2022-mar/2026 | Parser completo + 48 projetos nativos |
| Qwen | `data/raw/Qwen Data March 26/` (24MB) | 108 | 1.426 | fev/2025-mar/2026 | Parser completo |
| DeepSeek | `data/raw/DeepSeek Data Mar 27 2026/` (3MB) | 78 | 516 | jan/2025-mar/2026 | Parser completo |
| Perplexity | `data/raw/Perplexity Data/` (1.4MB) | 78 | 340 | ago/2024-mar/2026 | Parser completo |
| Gemini | `data/raw/Gemini Data/` (141MB, 2 contas) | 80 | 674 | out/2024-mar/2026 | Parser completo |
| NotebookLM | Extraido via Playwright (3 contas, 4.7GB) | 149 | 114 (17 chats + 8 briefs como system) | jun/2024-mar/2026 | Parser completo + 144 guides + 1.306 sources |

### Fase 2 — CLI parsed e unificado (2.354 sessoes, 124.078 msgs, 80.697 tool events)

| Fonte | Localizacao | Sessoes | Msgs | Tool Events | Periodo | Status |
|---|---|---|---|---|---|---|
| Claude Code | `data/raw/Claude Code Data/` (live, copia incremental) | 2.241 (474 human_ai + 1.767 ai_ai) | 121.489 | 74.722 | fev/2026-mar/2026 | Parser completo com subagents |
| Codex | `data/raw/Codex Data/` (live, copia incremental) | 104 | 2.407 | 5.889 | fev/2026-mar/2026 | Parser completo |
| Gemini CLI | `data/raw/Gemini CLI Data/` (live, copia incremental) | 11 | 182 | 86 | mar/2026 | Parser completo |

Subagents do Claude Code tem `interaction_type=ai_ai` e `parent_session_id` apontando pro parent. Filtrar com `WHERE interaction_type = 'human_ai'` pra analises sem distorcao.

### Fase 3 — Manual Saves (pendente parsing)

Conversas AI salvas manualmente no filesystem, resgatadas em 31/mar/2026. Inventario em `docs/research/inventario-txt-filesystem.md`.

| Formato | Localizacao | Arquivos | Periodo | Status |
|---|---|---|---|---|
| Clippings Obsidian (MD+YAML) | `data/raw/Manual Saves/clippings-obsidian/` | 21 (20 ChatGPT + 1 Claude.ai) | mai-nov/2025 | Parser completo |
| Copypaste web (TXT bruto) | `data/raw/Manual Saves/copypaste-web/` | 5 (Claude, GPT, Gemini x2, Qwen) | dez/2025 | Parser completo |
| Terminal Claude Code (TXT) | `data/raw/Manual Saves/terminal-claude-code/` | 3 sessoes pre-pipeline | fev/2026 | Parser completo |

18 dos 20 clippings ChatGPT caem no gap jul-set/2025 da extensao Chrome. Os 5 copypaste-web sao um episodio de comparative prompting (mesmo prompt pra 4 AIs).

### ChatGPT — Duas fontes complementares

- `chrome-extension/`: conversas via GPT2Claude Migration Kit (1.159 convs, 19k msgs)
- `openai-export/`: export oficial via email — sem conversas, mas com Files (1.133 arquivos, 248MB), DALL-E (17 geracoes, 9 linkadas a conversas), financeiro
- Tabelas auxiliares em `data/processed/chatgpt_auxiliary/`

### Projetos e linkagem cross-plataforma

- **Claude.ai:** 82 projetos em `claude_ai_project_metadata.parquet` (nome, descricao, system prompt, docs). 385 conversas linkadas a 72 projetos em `claude_ai_conversation_projects.parquet` (tagged_by=claude_ai_native). CSVs auxiliares: `projects_inventory.csv` (85 proj), `project_candidates.csv` (311 candidatos), `project_suggestions.csv` (991 sugestoes NLP)
- **ChatGPT:** 48 projetos nativos, 1.042 conversas linkadas em `chatgpt_conversation_projects.parquet` (tagged_by=chatgpt_native)
- **NotebookLM:** 1.306 sources (nomes de docs uploadados) em 144 notebooks — sinal pra clusterizacao tematica cross-plataforma

### Gemini — Attachments preservados

- `account-1/attachments/`: 105 imagens (96MB)
- `account-2/attachments/`: 66 imagens (34MB)

Detalhes de mapeamento por fonte e **excecoes/lacunas conhecidas** em `docs/research/inventario-fontes.md`.

## Key Docs

- **Backlog:** `docs/backlog.md` — o que esta feito, o que falta, lacunas conhecidas. **Consultar antes de iniciar trabalho novo.** A secao no topo "Mapa de ataque" tem tabela priorizada (#1-#28) consolidando tudo que esta aberto por area — ponto de entrada unico pra decidir onde atacar.
- **DVC runbook:** `docs/dvc-runbook.md` — comandos DVC, recuperacao de credenciais, troubleshooting OAuth. Data backup + versionamento no Google Drive.
- **Raw cleanup runbook:** `docs/raw-cleanup-runbook.md` — plano operacional pra fechar `data/raw/` plataforma a plataforma (extractor → reconciler → teste incremental → limpa antigos → DVC). Estado de cada uma das 7 plataformas, achados de cobertura legacy vs novos, decisoes transversais ja tomadas (Gemini preservar antigo+novo, NotebookLM more.design intocavel — 594MB sem acesso a conta). **Consultar antes de mexer em qualquer pasta de `data/raw/`.**
- **DVC setup manual:** `docs/dvc-setup-manual.md` — passo-a-passo pra montar o esquema DVC+Drive do zero (Google Cloud, OAuth, primeiro push). Use se precisar refazer em outra maquina.
- **Pipeline overview:** `docs/pipeline-overview.md` — como funciona o pipeline, pra nao-tecnicos
- **USP/MBA provas workflow:** `docs/usp-mba-provas-workflow.md` — pipeline que processa chats claude_ai de provas do MBA USP/ESALQ em mds distribuidos no vault externo (`~/Desktop/Data Science & Analytics/`). Script: `scripts/generate_usp_provas_md.py`. Estado: 15 mds processados, 1 prova pendente (Multinivel II).
- **Inventario fontes:** `docs/research/inventario-fontes.md` — detalhes de cada fonte, excecoes, mapeamentos
- **Filesystem chat-inputs registry:** `docs/research/filesystem-chat-inputs-registry.md` — registro contínuo (rolling) de arquivos achados no filesystem que são conversas AI completas ou inputs usados em chats. Complementa `inventario-txt-filesystem.md` (que foi pontual, 31/mar/2026). **Quando achar novo arquivo desse tipo, registrar aqui antes de esquecer.**
- **Fundamentacao teorica:** `docs/research/fundamentacao-teorica.md`
- **Specs:** `docs/superpowers/specs/` — design docs, gitignored
- **NotebookLM setup:** `docs/research/notebooklm-setup.md`
- **Gemini export setup:** `docs/research/gemini-export-setup.md`
- **Data profiling + enrichment:** `docs/research/data-profiling-enrichment.md` — registro de processo (title, model, account, mode)
- **Project enrichment:** `docs/research/project-enrichment-process.md` — registro de processo (project_group, 34 groups cross-plataforma)
- **Metodologia categorização:** `docs/research/metodologia-categorizacao-granularidade-assimetrica.md` — granularidade assimétrica, Sankey como método, dimensão autoetnográfica, inversão pragmática
- **Série canônica (em construção):** `notebooks/main/` — notebooks que substituirão progressivamente docs estáticos. **Ponto atual (14/abr/2026):** três notebooks canônicos completos, validados frase a frase pelo Marlon em 1ª pessoa.
  - **00-genese-storyline.md** — Parte I (gênese conceitual: faísca/insights → post → backup → init → enquadramento) + Parte II (viabilidade da coleta, 9 seções cronológicas 26-31/mar, plataforma por plataforma) + coda.
  - **01-padronizacao-storyline.md** — 7 blocos cronológicos (schema base, refinamentos de campos, code review + refactor + CLI, arquitetura algorítmico/curado, Fase 3 + 18 notebooks data-profile, reescrita do template 1/abr, fixes estruturais 2/10/13 abr). Fecha marcando o divisor padronização↔enrichment: gesto do 1/abr 11h47.
  - **02-categorizacao-storyline.md** — 3 blocos + coda (rodada 1 project_group, rodada 2 topic/secondary, V3→nb 13→nb 15 granularidade assimétrica). 3.268 human_ai 100% categorizadas. 4 parquets em `data/curated/`. Coda admite explicitamente que nada está conceitualmente redondo.
  - **03-metodologia-storyline.md** — 6 blocos: mapa de docs/memory, fundamentação teórica original (26/mar), metodologia da padronização (4 princípios), metodologia da categorização (granularidade assimétrica, Sankey como método, fadiga como variável), costura conceitual com GT Mixed Analysis (von Foerster + Latour + Knorr-Cetina + Péladeau, espelho/janela, violação dos pressupostos como informação, matriz epistemológica), 8 callouts de lacunas.
  - **04-analise-storyline.md** — 10 blocos + síntese: aplicação empírica do framework Cattell × técnicas × espelho/janela. 5 notebooks executores em `notebooks/analysis/main-04/` (P-mode, Q-mode, R-mode, Sequential, Platform Signatures). Achado metodológico: coocorrência não captura genealogia (topics são quase-exclusivos por chat), genealogia aparece no Sequential R-mode. Perguntas A e B respondidas empiricamente.
  - **Callouts de fundamentação executados (14/abr/2026):** `docs/research/fundamentacao-teorica.md` (expandido com 4 métodos autoetnográficos + Mixed Analysis + 5 camadas + perguntas A/B), `docs/research/framework-analitico.md` (novo), `docs/research/serie-canonica-como-dado.md` (novo), `docs/research/metodologia-categorizacao-granularidade-assimetrica.md` (conectado com espelho consciente).
  - **Próximo:** 05-analise (opcional, aprofundamentos), não iniciado. Drafts anteriores em `_backup-*` são IA-gerados e **não são autoridade** — usar dados, não vocabulário deles. Ver também seção no backlog.

## Notebooks (notebooks/)

### EDA (notebooks/eda/)

| # | Notebook | Conteudo |
|---|---|---|
| 08 | eda-unified | EDA cross-plataforma: streamgraph, temporal, 863 pares comparative prompting |
| 09 | eda-patterns | 10 padroes analiticos |
| 14 | overview-streamgraph | Streamgraph 10 fontes, human_ai vs ai_ai |

### Qualitizing (notebooks/qualitizing/)

| # | Notebook | Conteudo |
|---|---|---|
| 10 | arqueologia-tematica | 14 temas intelectuais, genealogia 24/mai-3/jun |
| 11 | grafo-genealogico | Grafo de evolucao conceitual |

### Data-profile (data-profile/)

18 notebooks com template padronizado (`_template.qmd`, 15 secoes). Tipos: web-chat, web-rag (NotebookLM), cli. Modulo compartilhado: `src/notebook_config.py`.

| # | Notebook | Conteudo |
|---|---|---|
| 00 | consolidado-geral | Profiling descritivo — todas as 10 fontes |
| 01 | consolidado-web-chat | Profiling — 6 fontes web-chat |
| 02 | consolidado-web-rag | Profiling — NotebookLM (3 contas) |
| 03 | consolidado-cli | Profiling — 3 fontes CLI |
| 04-13 | por ferramenta | Profiling individual por fonte + subcontas (Gemini 2, NotebookLM 3) |

### Archive (notebooks/archive/poc-exploration-data/)

Notebooks originais que liam JSON raw. Substituidos pelo data-profile. Preservados no git pra referencia.

## ALERTA: dados curados NUNCA podem ser sobrescritos

O pipeline (run_pipeline.py) substitui parquets em data/processed/ e data/unified/ a cada run. Isso e seguro pra dados parseados (sao recalculaveis). Mas dados curados manualmente (topic_id, categorizacao de projetos, correcoes) vivem em `data/curated/` e NUNCA devem ser apagados ou sobrescritos pelo pipeline. Se um passo de enrichment for adicionado ao pipeline, ele deve LER de data/curated/ e MERGEAR no unified — nunca o contrario.

## Conventions

- Commits: conventional commits em portugues via `~/.claude/scripts/commit.sh`
- data/raw/ e gitignored — dados pessoais nunca no repo
- Idioma do codigo: ingles (nomes de variaveis, funcoes). Comentarios e docs em portugues
- Quando o usuario pedir algo, fazer. Nao perguntar "quer que eu faca?". Nao propor alternativas quando a instrucao e clara. Entregar no formato util (links clicaveis, nao terminal output)
- **Timestamps em BRT naive** (`America/Sao_Paulo`) — parsers normalizam tudo via `BaseParser._ts` (ISO com/sem TZ, epoch). Nunca usar `pd.Timestamp(...)` direto em parser — sempre `self._ts(...)`. Historico do fix: `docs/research/timezone-fix-historico.md`
- **Claude Code stubs de orfãs** — 352 sessoes CC (13/jan-28/fev/2026) tiveram JSONL raiz perdido upstream. Parser reconstroi stub via `~/.claude/usage-data/session-meta/`. Identificados por `title LIKE '[orphan parent — % msgs originais, JSONL perdido]'`. Filtrar em analises de conteudo; `message_count` do stub nao bate com msgs reais no banco (conta o total original). Ver `docs/research/timezone-fix-historico.md#fix-2`

## Gestao de docs — atualizar JUNTO com o trabalho

Ao concluir qualquer tarefa, atualizar os docs afetados **no mesmo commit ou logo em seguida**. Nao deixar pra depois.

**O que atualizar e quando:**

| Gatilho | Atualizar | O que muda |
|---|---|---|
| Completou item do backlog | `docs/backlog.md` | Marcar [x], atualizar numeros na secao "Base atual" |
| Novo parser ou mudanca no schema | `CLAUDE.md` (Architecture, Data Sources) | Contagem de parsers, testes, fontes |
| Novo parser ou mudanca no schema | `docs/research/inventario-fontes.md` | Secao da fonte afetada |
| Novo parser ou mudanca no schema | `docs/pipeline-overview.md` | Numeros finais, secao da fonte |
| Descobriu lacuna ou achado novo | `docs/backlog.md` | Adicionar em "Lacunas" ou "Fios soltos" |
| Decisao arquitetural importante | MEMORY (tipo project) | Registrar o principio e o *por que* |
| Feedback do usuario sobre processo | MEMORY (tipo feedback) | Como trabalhar melhor |

**O que NAO duplicar:**
- MEMORY nao repete o backlog. Se e tarefa, vai no `docs/backlog.md`.
- MEMORY guarda *contexto* (decisoes, razoes, perfil), nao *estado* (o que falta fazer).

## Dissecação das órfãs — nb 15 (100% fechado, checklist preservado)

Notebook: `notebooks/enrichment/15-estrategia-orfas.qmd`. Estado: **938/938 classificadas (100%)** + **GT Lixo** com 182 convs inaproveitáveis + 5 recuperadas do lixo. Fechado em 2026-04-09. Doc do método: `docs/research/metodologia-categorizacao-granularidade-assimetrica.md`. Histórico + aprendizados em memory: `project_nb15_state.md`.

**Regras críticas (aprendidas ao longo do nb 15, aplicáveis a trabalhos futuros de categorização):**
- **SEMPRE** render+open após QUALQUER edição no .qmd — sem perguntar, sem acumular
- **NUNCA** aplicar cluster sem ler conteúdo real (títulos mentem — vários casos "Plotly Positron" era TQSA, "Obsidian plugin" era DataLab, etc.)
- **NUNCA** chutar conversation_ids truncados — sempre re-querar do DB (bug recorrente)
- **NUNCA** adicionar em `conv_topic_override` sem adicionar em `conv_pg_override` — conversa fica invisível
- **SEMPRE** que adicionar um topic value novo em `conv_topic_override`, registrar em `topic_promote` (2-tuple) ou `topic_promote_subsub` (3-tuple). **Bug histórico**: 37+ convs caíram em "Empty" silenciosamente porque topic values eram referenciados sem promote. Casos capturados: `Pre-GT Mixed Analysis`, `Sicredi - Desk Research`, `ACM+Repositories`, `Deepdive Mixed Analysis`, `Grounded Theory Memorando`, `Research Repository Genealogy`. **Cell de validação** no nb 15 detecta automaticamente desde abr/2026.
- **NUNCA** adicionar no meio dos dicts — sempre no FINAL
- **Mostrar dados antes de decidir** — o ritmo "investigar → mostrar → decidir → aplicar → renderizar" é inegociável
- **topic_promote** = 2-tuple (entity, sub) / **topic_promote_subsub** = 3-tuple (entity, sub, sub_sub) — NÃO confundir
- **Voice mode chatgpt** não é capturado pelo parser — colar conteúdo no arquivo manual `data/curated/chatgpt_voice_manual_content.md`
- **Sub_sub = episódio/artefato temático do projeto**, não conceito metodológico. Se é metodologia aplicável a vários projetos, sobe pra sub ou vira nota no doc de metodologia.
- **Empty-title ≠ lixo automático** — 1.7% das "empty-title claude_ai" tinham conteúdo real (ex: berço do Qualia). Sempre contar user msgs com LENGTH > 30 antes de descartar.
- **Ao finalizar sessão**: atualizar docs (metodologia, backlog), memory, e committar.

**Como consultar dados:**
- SEMPRE usar `from src.db import DuckDBManager` + `db = DuckDBManager('data/unified')` — ele registra todos os parquets como views automaticamente
- O parquet de enrichment esta em `data/curated/enriched_projects.parquet` — ler com `pd.read_parquet()`, NAO via DuckDB
- NUNCA usar `duckdb.connect()` direto ou `read_parquet()` no SQL — as views do DuckDBManager ja existem
- Fechar com `db.close()` no final

**Schema das views DuckDB (nomes exatos das colunas):**
- `conversations`: conversation_id, source, title, created_at, updated_at, message_count, model, account, mode, project, url, interaction_type, parent_session_id
- `messages`: message_id, conversation_id, source, sequence, role, content, model, created_at, account, token_count, word_count, attachment_names, content_types, thinking, tool_results
- `conversation_projects`: conversation_id, project_tag, tagged_by, confidence (NAO tem project_name — usar project_tag)
- `events`: event_id, conversation_id, message_id, source, event_type, tool_name, file_path, command, duration_ms, success, metadata_json

**Parquets curados em `data/curated/` (pd.read_parquet, NAO via DuckDB):**

| Parquet | Colunas | Descricao |
|---|---|---|
| `enriched_projects.parquet` | conversation_id, project_group, method | Rodada 1 — 2.011 convs, 39 groups |
| `topics_vocabulary.parquet` | topic, topic_type | Rodada 2 — 152 topics, 16 topic_types |
| `conversation_topics.parquet` | conversation_id, topic, role | Rodada 2 — 3.535 registros (primary + secondary) |
| `entity_hierarchy.parquet` | conversation_id, source, project_group, entity, sub_entity, sub_sub_entity | Hierarquia 4 niveis — 3.292 rows, 3.067 convs, 16 entities, 123 subs, 187 sub_subs. **Multi-membership preservado** (convs transversais aparecem 2x) |
| `entity_hierarchy_consolidated.parquet` | idem | Versao **single-PG** do entity_hierarchy (1 row por conv). Gerado pelo nb 16. Usar pra contagens matematicas (Sankeys, P/Q/R-mode). Usar o original pra leitura etnografica |
| `chatgpt_voice_candidates.parquet` | conversation_id, title, created_at, url, msg_count, placeholders, voice_score, classification, has_manual | Classificacao de convs ChatGPT suspeitas de voice mode. 4 niveis (full_voice/mostly_voice/mixed/occasional). `has_manual` indica se ha transcricao em `chatgpt_voice_manual_content.md`. Gerado pelo nb 17 |

- `enriched_projects`: project_group e valor exato (ex: "DataLab GAS, Estapar, Eduzz NPS", nao "multi-membership"). Multi-memberships usam virgula no nome — filtrar com `==` exato, nao `LIKE`
- `conversation_topics`: role e "primary" ou "secondary". Para ver TUDO de um topic: `topics[topics['topic'] == 'MCA']` (sem filtrar role). Topics e secondaries usam o mesmo vocabulario controlado.
- `topics_vocabulary`: vocabulario unificado. Todo valor em conversation_topics.topic existe aqui.
- `entity_hierarchy`: hierarquia derivada do nb 15. sub_sub_entity e sub_entity podem ser None (atômicos puros pulam niveis). Multi-membership gera multiplas rows por conversation_id. PG e scaffolding visual (util pra Sankeys), entity/sub/sub_sub sao a classificacao real.
- `entity_hierarchy_consolidated`: **camada complementar** gerada pelo nb 16 a partir do `entity_hierarchy`. Mesma estrutura mas 1 row por conversation_id (multi-membership colapsado: 224 Qualia+Mirror → primário Obsidian Qualia Coding; 1 EITA.md → primário GT Mixed Analysis). Usar sempre que a analise depender de contagem honesta (Sankeys, P/Q/R-mode, correlacoes). Pra leitura etnografica (quais convs transversais entre projetos?), usar o original.
- Os 3 primeiros parquets sao complementares (JOIN por conversation_id). Gerados pelo notebook `05-project-enrichment-v2.qmd`. O 4o (`entity_hierarchy`) e gerado pelo `15-estrategia-orfas.qmd`. O 5o (`entity_hierarchy_consolidated`) pelo `16-consolidacao-single-pg.qmd`.

**Dicas DuckDB (evitar erros comuns):**
- `content` pode ser NULL — usar `COALESCE(content, '')` antes de funcoes de string
- Truncar texto: usar `content[:300]` (slice Python-style) ou `LEFT(COALESCE(content, ''), 300)`
- Strings: aspas simples `'texto'`, nao aspas duplas
- Schema completo das tabelas: ver `docs/pipeline-overview.md` (diagrama ER com todas as colunas)
