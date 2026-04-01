# AI Interaction Analysis

Estudo longitudinal N=1 da interacao entre um usuario e multiplas plataformas de inteligencia artificial ao longo de ~3.3 anos (dez/2022 — mar/2026).

Combina tecnicas de data science (ETL, NLP, EDA) com fundamentacao teorica em Conversation Analysis, Human-AI Interaction e autoethnografia para analisar ~161k mensagens em 13 fontes.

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
data/raw/           → exports originais (gitignored)
data/processed/     → parquets por fonte no schema unificado
data/unified/       → parquets consolidados (merge de todas as fontes)
data/curated/       → anotacoes humanas (NUNCA sobrescrito pelo pipeline)
src/schema/         → dataclasses do schema unificado
src/parsers/        → 13 parsers (herdam BaseParser)
src/db.py           → DuckDB manager
src/merge.py        → merge de parquets com dedup
scripts/            → pipeline (run_pipeline.py), copia CLI (copy_cli_data.py), enrichment
notebooks/data-profile/ → 18 notebooks de profiling descritivo (template padronizado)
notebooks/eda/          → analise exploratoria (08, 09, 14)
notebooks/qualitizing/  → analise qualitativa/interpretativa (10, 11)
docs/research/      → fundamentacao teorica, inventario de fontes
```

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

- [x] 13 parsers completos (7 web + 3 CLI + 3 manual saves)
- [x] Schema unificado (Conversation, Message, ToolEvent, ConversationProject)
- [x] Pipeline orquestrado com merge e dedup
- [x] Copia incremental de dados CLI live
- [x] 153 testes (16 arquivos)
- [x] Projetos extraidos (82 Claude.ai + 48 ChatGPT)
- [x] 18 notebooks data-profile (template padronizado)
- [x] 3 notebooks EDA (cross-plataforma, padroes, streamgraph)
- [x] 2 notebooks qualitizing (arqueologia tematica, grafo genealogico)
- [x] Enrichment: episode_id (863 pares de comparative prompting)
- [x] Fundamentacao teorica
- [ ] Enrichment: topic_id (curado), calibracao episode_id
- [ ] Analise de subagents (1.767 sessoes AI-AI)
- [ ] Cruzamento temporal com Archaeologist (392 projetos, 21 anos)
