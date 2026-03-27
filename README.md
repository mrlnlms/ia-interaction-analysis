# AI Interaction Analysis

Estudo longitudinal N=1 da interacao entre um usuario e multiplas plataformas de inteligencia artificial ao longo de ~2 anos (jun/2024 — mar/2026).

Combina tecnicas de data science (ETL, NLP, EDA, feature engineering) com fundamentacao teorica em Conversation Analysis, Human-AI Interaction e autoethnografia para analisar ~172k mensagens em 6+ plataformas.

## Fontes de dados

| Fonte | Conversas | Mensagens | Periodo |
|---|---|---|---|
| Claude.ai | 991 | 24.947 | nov/2024 — mar/2026 |
| Claude Code | 838 sessoes | 142.778 | fev — mar/2026 |
| Qwen | 110 | 1.711 | fev/2025 — mar/2026 |
| DeepSeek | 78 | 714 | jan/2025 — mar/2026 |
| NotebookLM | 147 notebooks | — | jun/2024 — mar/2026 |
| ChatGPT | pendente | — | — |
| Perplexity | 78 | 340 | ago/2024 — mar/2026 |

## Stack

- **Python 3.12+** — ETL, parsers, feature engineering
- **DuckDB** — consultas SQL sobre parquets
- **pandas** — transformacoes
- **Quarto (.qmd)** — notebooks de analise
- **Positron** — IDE

## Estrutura

```
data/raw/           → exports originais (gitignored)
data/processed/     → parquets por fonte no schema unificado
data/unified/       → parquets consolidados
src/schema/         → dataclasses do schema unificado
src/parsers/        → parser por fonte (herdam BaseParser)
src/db.py           → DuckDB manager
src/merge.py        → merge de parquets
notebooks/          → QMDs de inventario e analise
docs/research/      → fundamentacao teorica, inventario de fontes
```

## Fundamentacao teorica

- **Design:** estudo longitudinal + transversal (mixed-design), N=1, autoethnografia
- **Conversation Analysis:** Sacks, Schegloff & Jefferson (1974)
- **Human-AI Interaction:** Morris (Google DeepMind), Liao (U. Michigan)
- **Autoethnografia aplicada a AI:** Wang (2025), Panke (2025)

Detalhes em `docs/research/fundamentacao-teorica.md`.

## Status

- [x] Scaffold do projeto (schema, parsers, DuckDB, testes)
- [x] Fundamentacao teorica
- [x] Inventario de fontes (DeepSeek, Qwen, Claude.ai, Claude Code, NotebookLM)
- [ ] Export do ChatGPT
- [x] Export do Perplexity (78 threads via Playwright scraper)
- [ ] Parsers concretos por fonte
- [ ] EDA inicial
- [ ] Feature engineering
- [ ] Analises tematicas (longitudinal, comparativa, linguistica)
