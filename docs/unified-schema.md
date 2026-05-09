# Unified Schema Contract

Contrato de colunas das tabelas de `data/unified/`. **Mudanca de schema no filho deve virar PR aqui antes da quebra silenciosa em notebook.** Smoke test: `scripts/smoke_test_unified.py`.

Fonte: `data/unified/` (frozen, importado do filho `multi-ai-session-data-extractor` via `dvc import`).

## Visao geral

| Tabela | Linhas | PK | Observacao |
|---|---|---|---|
| `conversations` | 7.628 | `conversation_id` (UNIQUE global) | 1 row por chat |
| `messages` | 279.739 | `(message_id, conversation_id, source)` composta | message_id reaproveitado entre sessoes claude_code (subagents) |
| `conversation_projects` | 1.992 | `(conversation_id, project_tag)` composta | N rows por conv (multi-tag) |
| `events` | 161.430 | `(event_id, conversation_id, source)` composta | tool calls, edits, comandos |

## VALID_SOURCES (12 fontes)

`chatgpt`, `claude_ai`, `claude_code`, `codex`, `deepseek`, `gemini`, `gemini_cli`, `grok`, `kimi`, `notebooklm`, `perplexity`, `qwen`.

## conversations (25 colunas)

| Coluna | Tipo | Null? | Notas |
|---|---|---|---|
| `conversation_id` | VARCHAR | NO | PK |
| `source` | VARCHAR | NO | em VALID_SOURCES |
| `title` | VARCHAR | YES | Stubs orfas: `[orphan parent — N msgs originais, JSONL perdido]` |
| `created_at` | TIMESTAMP (BRT naive) | YES | 13 nulls esperados em claude_code (orfas reconstruidas) |
| `updated_at` | TIMESTAMP (BRT naive) | YES | |
| `message_count` | BIGINT | YES | |
| `model` | VARCHAR | YES | claude_ai pode ser None |
| `account` | VARCHAR | YES | gemini tem 2 contas, notebooklm tem 3 |
| `mode` | VARCHAR | YES | NotebookLM: chat/audio/video/etc |
| `project` | VARCHAR | YES | nome do projeto Claude.ai/ChatGPT |
| `url` | VARCHAR | YES | 2.649/2.651 preenchidos |
| `interaction_type` | VARCHAR | YES | `human_ai` ou `ai_ai` (subagents) |
| `parent_session_id` | VARCHAR | YES | preenchido em ai_ai (claude_code subagent) |
| `project_id` | VARCHAR | YES | id ChatGPT |
| `gizmo_id` | VARCHAR | YES | ChatGPT GPTs |
| `gizmo_name` | INTEGER | YES | (atencao: tipo INTEGER pode estar errado upstream) |
| `gizmo_resolved` | BOOLEAN | YES | |
| `is_preserved_missing` | BOOLEAN | YES | conv "preservada" apos sumir do servidor |
| `last_seen_in_server` | TIMESTAMP | YES | |
| `is_pinned` | BOOLEAN | YES | |
| `is_archived` | BOOLEAN | YES | |
| `is_temporary` | BOOLEAN | YES | |
| `summary` | VARCHAR | YES | |
| `settings_json` | VARCHAR | YES | |
| `capture_method` | VARCHAR | YES | bookmarklet, api, export, etc |

## messages (26 colunas)

| Coluna | Tipo | Null? | Notas |
|---|---|---|---|
| `message_id` | VARCHAR | NO | PK (parte da composta) — reusado entre sessoes claude_code |
| `conversation_id` | VARCHAR | NO | FK conversations + parte da PK composta |
| `source` | VARCHAR | NO | em VALID_SOURCES |
| `sequence` | BIGINT | YES | ordem na conversa |
| `role` | VARCHAR | NO | `user`, `assistant`, `system`, `tool` |
| `content` | VARCHAR | YES | pode ser None (system msgs hidden) — usar `COALESCE(content, '')` |
| `model` | VARCHAR | YES | |
| `created_at` | TIMESTAMP (BRT naive) | YES | ChatGPT: ~4.46% null em system hidden msgs |
| `account` | VARCHAR | YES | |
| `token_count` | DOUBLE | YES | |
| `word_count` | BIGINT | YES | preenchido em todas |
| `attachment_names` | VARCHAR | YES | csv de paths (`_images/...png,_images/...jpg`) — claude_code: 781 msgs com refs em `data/raw/Claude Code/_images/` (importado via subpath) |
| `content_types` | VARCHAR | YES | csv tipos de bloco (text, image, tool_use, tool_result, etc) |
| `thinking` | VARCHAR | YES | extended thinking (Claude) |
| `tool_results` | INTEGER | YES | count de tool results na msg |
| `branch_id` | VARCHAR | YES | branches em conversas regen |
| `asset_paths` | VARCHAR[] | YES | array de paths (separado de attachment_names) |
| `finish_reason` | VARCHAR | YES | |
| `is_hidden` | BOOLEAN | YES | system hidden ChatGPT (`is_visually_hidden_from_conversation`) |
| `hidden_reason` | VARCHAR | YES | |
| `is_voice` | BOOLEAN | YES | ChatGPT voice mode (cross-ref `data/curated/chatgpt_voice_candidates.parquet`) |
| `voice_direction` | VARCHAR | YES | input/output |
| `citations_json` | VARCHAR | YES | Perplexity, Gemini |
| `attachments_json` | VARCHAR | YES | metadata de anexos |
| `start_timestamp` | TIMESTAMP | YES | duracao msg (CLI) |
| `stop_timestamp` | TIMESTAMP | YES | |

## conversation_projects (4 colunas)

| Coluna | Tipo | Null? | Notas |
|---|---|---|---|
| `conversation_id` | VARCHAR | NO | FK + PK composta |
| `project_tag` | VARCHAR | NO | nome do projeto (use `project_tag`, nao `project_name`) |
| `tagged_by` | VARCHAR | YES | quem tagueou (export, parser, etc) |
| `confidence` | INTEGER | YES | nao usado em pratica |

## events (12 colunas)

| Coluna | Tipo | Null? | Notas |
|---|---|---|---|
| `event_id` | VARCHAR | NO | PK composta |
| `conversation_id` | VARCHAR | NO | FK |
| `message_id` | VARCHAR | YES | nem todo evento tem message |
| `source` | VARCHAR | NO | |
| `event_type` | VARCHAR | YES | tool_call, edit, command, etc |
| `tool_name` | VARCHAR | YES | nome da tool (Read, Edit, Bash, ...) |
| `file_path` | VARCHAR | YES | preenchido em events de arquivo |
| `command` | VARCHAR | YES | preenchido em events Bash |
| `duration_ms` | DOUBLE | YES | |
| `success` | BOOLEAN | YES | |
| `metadata_json` | VARCHAR | YES | |
| `result` | VARCHAR | YES | |

## agent_memories (13 colunas, adicionada 2026-05-07)

Memorias do agente entre sessoes (Claude Code per-project, Codex global). Filha auxiliar — fora das 4 canonicas validadas pelo smoke. Smoke test atual ignora; querys precisam carregar via `read_parquet`.

| Coluna | Tipo | Null? | Notas |
|---|---|---|---|
| `memory_id` | VARCHAR | NO | PK composta `(source, memory_id)`. Format `<source>:<project_key|>:<file_name>` |
| `source` | VARCHAR | NO | `claude_code` ou `codex` |
| `project_path` | VARCHAR | YES | cwd decodificado (claude_code); NULL pra codex (memorias globais). Joina com `conversations.project` |
| `project_key` | VARCHAR | YES | encoded-cwd raw, ex: `-Users-x-Desktop-proj`. NULL pra codex |
| `file_name` | VARCHAR | NO | ex: `user_profile.md`, `MEMORY.md` |
| `name` | VARCHAR | YES | frontmatter YAML `name` |
| `description` | VARCHAR | YES | frontmatter YAML `description` (one-liner) |
| `kind` | VARCHAR | NO | `user`, `feedback`, `project`, `reference`, `index`, `other` |
| `content` | VARCHAR | NO | markdown bruto inteiro (frontmatter incluso — fonte canonica) |
| `content_size` | BIGINT | NO | bytes UTF-8 |
| `created_at` | TIMESTAMP | YES | mtime na origem (best effort) |
| `updated_at` | TIMESTAMP | YES | mtime na origem |
| `is_preserved_missing` | BOOLEAN | NO | `True` se arquivo deletado do home, mantido em raw |

Volume tipico: ~250 rows por user ativo (Claude Code), 0 rows pra Codex hoje.

## Mudancas que viram PR aqui

- **Adicao de coluna**: PR aqui antes do filho commitar. Documenta tipo + semantica + null policy.
- **Renomeacao**: PR aqui + nota de migracao em notebooks que usam o campo.
- **Mudanca de tipo**: PR aqui + checar smoke test.
- **Mudanca em VALID_SOURCES**: PR aqui (afeta filtros transversais).

## Como rodar smoke test

```bash
python scripts/smoke_test_unified.py
```

Valida schema + NOT NULLs + VALID_SOURCES + linhas nao encolheram vs baseline. Baseline em `scripts/.smoke_baseline.json` (gitignored, criado/atualizado a cada run que passa).
