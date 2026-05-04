# AI Interaction Analysis

Estudo longitudinal N=1 da interacao entre um usuario e multiplas plataformas de inteligencia artificial ao longo de ~3.3 anos (dez/2022 — mar/2026).

Combina tecnicas de data science (DuckDB, NLP, EDA) com fundamentacao teorica em Conversation Analysis, Human-AI Interaction e autoethnografia para analisar ~161k mensagens em 13 fontes.

> **Captura, parse e merge canonicos vivem em projeto separado** desde 2026-04-27: `~/Desktop/multi-ai-session-data-extractor/` (potencialmente opensource).
> Aqui ficou apenas a parte de **analise**: enrichment curado, notebooks de pesquisa, fundamentacao teorica.
> `data/processed/` e `data/unified/` chegam por `dvc import` do filho (read-only). `data/curated/` eh trabalho deste projeto.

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

- **Python 3.12+**
- **DuckDB** — consultas SQL sobre parquets
- **pandas / pyarrow** — transformacoes
- **Quarto (.qmd)** — notebooks de analise
- **Positron** — IDE
- **DVC** — versionamento + import dos parquets canonicos do filho

## Estrutura

```
data/processed/    → parquets por fonte (DVC import do filho, frozen, read-only)
data/unified/      → parquets consolidados (DVC import do filho, frozen, read-only)
data/curated/      → enrichment curado deste projeto (DVC tracked)

src/db.py          → DuckDBManager (registra parquets como views)
src/notebook_config.py → COLORS, LABELS, TYPES dos notebooks
src/features/      → enrichment algoritmico (episode_id)

scripts/           → render notebooks, enrichment, USP/MBA workflow
notebooks/main/    → storyline canonica autoetnografica (5 storylines)
notebooks/data-profile/ → 18 notebooks de profiling (template padronizado)
notebooks/eda/     → analise exploratoria
notebooks/qualitizing/  → analise qualitativa/interpretativa
notebooks/enrichment/   → categorizacao (rodadas humanas, gera curated/)
notebooks/analysis/     → framework analitico (Cattell × tecnicas)

docs/research/     → fundamentacao teorica, inventario de fontes, metodologia
docs/superpowers/  → specs e plan archive
```

## Como rodar

```bash
# Setup
python3 -m venv .venv && source .venv/bin/activate && pip install -e ".[dev]"

# Atualizar dados canonicos (puxa nova versao do filho via gdrive)
dvc update data/processed.dvc data/unified.dvc

# Render notebooks
./scripts/render.sh notebooks/eda

# Enrichment local
python scripts/run_enrichment.py

# Tests
pytest
```

Detalhes do DVC em `docs/dvc-runbook.md`.

## Fundamentacao teorica

- **Design:** estudo longitudinal + transversal (mixed-design), N=1, autoethnografia
- **Conversation Analysis:** Sacks, Schegloff & Jefferson (1974)
- **Human-AI Interaction:** Morris (Google DeepMind), Liao (U. Michigan)
- **Autoethnografia aplicada a AI:** Wang (2025), Panke (2025)
- **Framework analitico:** Cattell (1952) × tecnicas QDA × espelho/janela

Detalhes em `docs/research/fundamentacao-teorica.md` e `docs/research/framework-analitico.md`.

## Status

- [x] Schema unificado consumido via DVC import do filho
- [x] DuckDBManager registrando 4 views (conversations, messages, conversation_projects, events)
- [x] 5 parquets curados em `data/curated/` (enriched_projects, topics_vocabulary, conversation_topics, entity_hierarchy, entity_hierarchy_consolidated, chatgpt_voice_candidates)
- [x] 18 notebooks data-profile (template padronizado)
- [x] Notebooks EDA, qualitizing, analysis
- [x] 5 storylines canonicas (notebooks/main/)
- [x] Enrichment: episode_id, project_group, topics, entity_hierarchy
- [x] Fundamentacao teorica + framework analitico
- [ ] Calibracao episode_id (validate_episode_window)
- [ ] Analise de subagents (1.767 sessoes AI-AI)
- [ ] Cruzamento temporal com Archaeologist (392 projetos, 21 anos)
- [ ] Storyline 05-analise (aprofundamentos)
