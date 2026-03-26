# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Estudo longitudinal de interacao humano-AI. Dados exportados de Claude.ai, ChatGPT, Qwen e Claude Code sao parseados, padronizados em parquet e consultados via DuckDB. Analises em Quarto (.qmd) no Positron.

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

- **Schema:** `src/schema/models.py` — dataclasses (Conversation, Message, ClaudeCodeEvent, ConversationProject) com conversao pra DataFrame
- **Parsers:** herdam `src/parsers/base.py` (BaseParser). Um arquivo por fonte em `src/parsers/`
- **DuckDB:** `src/db.py` (DuckDBManager) registra parquets como views, queries retornam DataFrames
- **Merge:** `src/merge.py` concatena parquets de `data/processed/` em `data/unified/`

## Conventions

- Commits: conventional commits em portugues via `~/.claude/scripts/commit.sh`
- data/raw/ e gitignored — dados pessoais nunca no repo
- Idioma do codigo: ingles (nomes de variaveis, funcoes). Comentarios e docs em portugues
- Spec do projeto: `docs/superpowers/specs/2026-03-26-ai-interaction-analysis-design.md`
