# AI Interaction Analysis

Estudo longitudinal N=1 da interacao entre um usuario e multiplas plataformas de inteligencia artificial ao longo de ~3.3 anos (dez/2022 — mar/2026).

Combina tecnicas de data science (ETL, NLP, EDA) com fundamentacao teorica em Conversation Analysis, Human-AI Interaction e autoethnografia para analisar ~161k mensagens em 13 fontes.

> **Captura de dados vive em projeto separado** desde 2026-04-27: `~/Desktop/multi-ai-session-data-extractor/` ([repo standalone potencialmente opensource](../multi-ai-session-data-extractor/)).
> Extractors, reconcilers, sync orquestradores, fail-fast contra discovery flakey e download cumulativo de binarios moram la. Aqui ficou a parte de **analise**: schema, merge cross-platform, enrichment curado, notebooks de pesquisa.

## Fontes de dados

### Plataformas web (interacao humano-AI)

| Fonte | Conversas | Mensagens | Periodo |
|---|---|---|---|
| ChatGPT | 1.167 | 16.918 | dez/2022 — mar/2026 |
| Claude.ai | 996 | 25.035 | nov/2024 — mar/2026 |
| Qwen | 108 | 1.426 | fev/2025 — mar/2026 |
| DeepSeek | 78 | 516 | jan/2025 — mar/2026 |
| Perplexity | 78 | 340 | ago/2024 — mar/2026 |
| Gemini | 80 | 674 | out/2024 — mar/2026 |
| NotebookLM | 149 | 114 | jun/2024 — mar/2026 |

### Ferramentas CLI (interacao humano-AI + AI-AI)

| Fonte | Sessoes human-AI | Sessoes AI-AI | Mensagens | Tool Events | Periodo |
|---|---|---|---|---|---|
| Claude Code | 404 | 1.767 | 122.153 | 80.796 | fev — mar/2026 |
| Codex | 104 | — | 2.407 | 5.889 | fev — mar/2026 |
| Gemini CLI | 11 | — | 182 | 86 | mar/2026 |

### Manual saves (conversas resgatadas do filesystem)

| Formato | Arquivos | Periodo |
|---|---|---|
| Clippings Obsidian (MD+YAML) | 21 | mai — nov/2025 |
| Copypaste web (TXT bruto) | 5 | dez/2025 |
| Terminal Claude Code (TXT) | 3 | fev/2026 |

### Totais

| Metrica | Valor |
|---|---|
| Fontes | 13 (10 originais + 3 manual saves) |
| Conversas (human-AI) | 3.202 |
| Conversas (AI-AI / subagents) | 1.767 |
| Total conversas | 4.969 |
| Total mensagens | 161.307 |
| Total tool events | 80.627 |
| Projetos linkados | 130 (82 Claude.ai + 48 ChatGPT) |
| Periodo | dez/2022 — mar/2026 |

## Stack

- **Python 3.12+** — ETL, parsers
- **DuckDB** — consultas SQL sobre parquets
- **pandas** — transformacoes
- **Quarto (.qmd)** — notebooks de analise
- **Positron** — IDE
- **Playwright** — scraping (Gemini, NotebookLM)

## Estrutura

```
data/raw/           → exports originais (gitignored, fonte de captura migrou pro projeto novo)
data/processed/     → parquets por fonte no schema unificado
data/unified/       → parquets consolidados (merge de todas as fontes)
data/curated/       → anotacoes humanas (NUNCA sobrescrito pelo pipeline)
src/schema/         → dataclasses do schema unificado (compartilhado com projeto novo)
src/parsers/        → 13 parsers (compartilhado com projeto novo enquanto migracao em andamento)
src/db.py           → DuckDB manager (so analise)
src/merge.py        → merge de parquets com dedup (so analise)
src/features/       → enrichment algoritmico (episode_id)
scripts/            → pipeline (run_pipeline.py), enrichment, copia CLI legacy
notebooks/main/         → 4 notebooks canonicos (storyline autoetnografica)
notebooks/data-profile/ → 18 notebooks de profiling descritivo (template padronizado)
notebooks/eda/          → analise exploratoria (08, 09, 14)
notebooks/qualitizing/  → analise qualitativa/interpretativa (10, 11)
notebooks/enrichment/   → notebooks de categorizacao (rodadas humanas)
docs/research/      → fundamentacao teorica, inventario de fontes
```

**Onde captura mora agora:** `~/Desktop/multi-ai-session-data-extractor/` (extractors via API, reconcilers cumulativos, sync orquestrador 5 etapas — ChatGPT entregue, outras 6 plataformas em fila).

## Pipeline

```
Raw JSON (data/raw/)
  → Parser (src/parsers/)     → Parquet (data/processed/)
  → Merge (src/merge.py)      → Unified Parquet (data/unified/)
  → Enrichment (scripts/)     → episode_id, campos derivados
  → DuckDB (src/db.py)        → SQL queries
  → Quarto notebooks          → analises
```

```bash
python scripts/copy_cli_data.py    # copia incremental de dados CLI live
python scripts/run_pipeline.py     # roda 13 parsers + merge
python scripts/run_enrichment.py   # enrichments pos-merge (episode_id)
```

## Fundamentacao teorica

- **Design:** estudo longitudinal + transversal (mixed-design), N=1, autoethnografia
- **Conversation Analysis:** Sacks, Schegloff & Jefferson (1974)
- **Human-AI Interaction:** Morris (Google DeepMind), Liao (U. Michigan)
- **Autoethnografia aplicada a AI:** Wang (2025), Panke (2025)

Detalhes em `docs/research/fundamentacao-teorica.md`.

## Status

### Analise (este repo)

- [x] Schema unificado (Conversation, Message, ToolEvent, ConversationProject)
- [x] Pipeline orquestrado com merge e dedup
- [x] 153 testes (16 arquivos)
- [x] Projetos extraidos (82 Claude.ai + 48 ChatGPT)
- [x] 18 notebooks data-profile (template padronizado)
- [x] 3 notebooks EDA (cross-plataforma, padroes, streamgraph)
- [x] 2 notebooks qualitizing (arqueologia tematica, grafo genealogico)
- [x] 4 notebooks main (storyline canonica autoetnografica)
- [x] Enrichment: episode_id (863 pares de comparative prompting)
- [x] Enrichment curado: project_group (rodada 1), topics (rodada 2), entity_hierarchy
- [x] Fundamentacao teorica + framework analitico
- [ ] Calibracao episode_id, validate_episode_window
- [ ] Analise de subagents (1.767 sessoes AI-AI)
- [ ] Cruzamento temporal com Archaeologist (392 projetos, 21 anos)
- [ ] Apontar pipeline pra parquets do projeto novo (quando parser rewrite estiver pronto)

### Captura (migrou pra `multi-ai-session-data-extractor`)

- [x] 13 parsers completos (7 web + 3 CLI + 3 manual saves) — copia compartilhada com novo
- [x] ChatGPT: ciclo completo no novo (sync 5 etapas, fail-fast, hardlink, preservation)
- [ ] Claude.ai, Gemini, NotebookLM, Qwen, DeepSeek, Perplexity: replicar padrao no novo
