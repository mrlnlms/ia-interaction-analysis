# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Estudo longitudinal N=1 de interacao humano-AI (~172k mensagens, jun/2024-mar/2026). Dados de Claude.ai, Claude Code, ChatGPT, Qwen, DeepSeek e Perplexity sao parseados, padronizados em parquet e consultados via DuckDB. Analises em Quarto (.qmd) no Positron. Fundamentacao teorica em Conversation Analysis, Human-AI Interaction e autoethnografia.

## Commands

```bash
# Setup
python3 -m venv .venv && source .venv/bin/activate && pip install -e ".[dev]"

# Tests
pytest                           # todos
pytest tests/parsers/ -v         # so parsers
pytest tests/test_db.py -v       # so DuckDB
pytest -k "test_name" -v         # um teste especifico

# Pipeline (quando houver dados)
# 1. Parser: src/parsers/<fonte>.py → data/processed/
# 2. Merge:  src/merge.py          → data/unified/
# 3. Query:  src/db.py             → DuckDB sobre parquets
```

## Architecture

```
Raw JSON (data/raw/) → Parser (src/parsers/) → Parquet (data/processed/)
                                              → Merge (src/merge.py) → Unified Parquet (data/unified/)
                                              → DuckDB (src/db.py) → SQL queries
                                              → QMD notebooks (notebooks/)
```

- **Schema:** `src/schema/models.py` — dataclasses (Conversation, Message, ClaudeCodeEvent, ConversationProject) com conversao pra DataFrame. VALID_SOURCES: claude_ai, chatgpt, qwen, claude_code, deepseek, perplexity
- **Parsers:** herdam `src/parsers/base.py` (BaseParser). Um arquivo por fonte em `src/parsers/`
- **DuckDB:** `src/db.py` (DuckDBManager) registra parquets como views, queries retornam DataFrames
- **Merge:** `src/merge.py` concatena parquets de `data/processed/` em `data/unified/`

## Data Sources

| Fonte | Localizacao | Status |
|---|---|---|
| Claude.ai | `data/raw/Claude Data Mar 26 2026/` (292MB) | Inventario feito |
| Claude Code | `~/.claude/projects/` (live, 838 sessoes) | Inventario feito |
| Qwen | `data/raw/Qwen Data March 26/` | Inventario feito |
| DeepSeek | `data/raw/DeepSeek Data Mar 27 2026/` | Inventario feito |
| NotebookLM | Extraido via Playwright (147 notebooks, 3 contas) | Inventario feito |
| ChatGPT | Aguardando export | Pendente |
| Perplexity | `data/raw/Perplexity Data/` (78 threads, 340 msgs) | Inventario feito |

Detalhes de mapeamento por fonte em `docs/research/inventario-fontes.md`.

## Key Docs

- **Spec:** `docs/superpowers/specs/2026-03-26-ai-interaction-analysis-design.md` (gitignored)
- **Fundamentacao teorica:** `docs/research/fundamentacao-teorica.md`
- **Inventario fontes:** `docs/research/inventario-fontes.md`
- **NotebookLM setup:** `docs/research/notebooklm-setup.md`

## Conventions

- Commits: conventional commits em portugues via `~/.claude/scripts/commit.sh`
- data/raw/ e gitignored — dados pessoais nunca no repo
- Idioma do codigo: ingles (nomes de variaveis, funcoes). Comentarios e docs em portugues
- Modo instrucional: preferir guiar o usuario em vez de criar codigo automaticamente (exceto tarefas mecanicas)
