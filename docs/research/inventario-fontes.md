# Inventario de Fontes de Dados

Documento vivo. Atualizado conforme novas fontes sao exploradas.

---

## Excecoes e lacunas conhecidas

Registro centralizado de dados ausentes, orfaos, sinteticos ou nao-extraidos no pipeline. Util pra saber o que falta vs. o que e limitacao da fonte.

### Dados ausentes (limitacao do export)

| Fonte | Excecao | Qtd | Motivo |
|---|---|---|---|
| Claude.ai | Modelo nao identificavel | 25.035 msgs | Export da Anthropic nao inclui campo model |
| Gemini | Modelo nao identificavel | 674 msgs | DOM scraping nao expoe modelo |
| Gemini | Mensagens sem timestamp | 9/674 | MyActivity nao cobriu 100% dos prompts |
| Perplexity | Sem timestamps por mensagem | 340 msgs | Extraido via DOM, so tem last_query_datetime por thread |
| DeepSeek | Attachments no raw nao extraidos | 47 msgs | Parser nao extrai campo `files` — pendente |
| Qwen | Token counts nativos nao extraidos | 1.426 msgs | `content_list[].usage` existe no raw, parser nao extrai |
| Qwen | Thinking/reasoning nao extraido | ~msgs assistant | `reasoning_content` existe no raw, parser nao extrai |
| Copilot/Bing | Dados permanentemente perdidos | desconhecido | Microsoft deleta apos 90 dias de inatividade |
| Cursor IDE | Sessoes perdidas | ~todas | Fonte fantasma, 1 transcript sobreviveu |

### Dados inacessiveis

| Fonte | Excecao | Qtd | Motivo |
|---|---|---|---|
| NotebookLM | Notebooks sem notebook.json | 2/149 | Compartilhados com acesso revogado (historia-tatuagem, untitled) |
| NotebookLM | Conteudo original dos sources | 1.306 sources | PDFs/URLs uploadados pelo usuario nao vieram no export |

### Dados vazios (estado legitimo)

| Fonte | Excecao | Qtd | Motivo |
|---|---|---|---|
| NotebookLM | Notebooks sem guide nem sources | 3/149 | Criados vazios, nunca tiveram conteudo |
| NotebookLM | Notebooks sem chat | 132/149 | Maioria dos notebooks e usado pra audio/guide, nao chat |
| NotebookLM | Notebooks sem audio gerado | 21/149 | Nunca geraram overviews/briefs |
| Claude.ai | Projetos sem descricao | 64/82 | Usuario nao preencheu |
| Claude.ai | Projetos sem system prompt | 50/82 | Usuario nao configurou |
| Claude.ai | Projetos sem docs | 17/82 | Projeto usado so como agrupador |
| Claude.ai | Conversas sem projeto | 611/996 | Conversas avulsas, fora de projetos |
| ChatGPT | Conversas sem projeto | 125/1.167 | Conversas anteriores a feature de projetos |

### Dados sinteticos (criados pelo parser)

| Fonte | Excecao | Qtd | Motivo |
|---|---|---|---|
| ChatGPT | Conversas sinteticas DALL-E | 8 | 6 in-conversation (conv perdida no export Chrome) + 2 standalone do DALL-E Labs. Criadas pelo parser pra preservar referencia as imagens |

### Campos definidos no schema mas nao populados

| Campo | Status | Nota |
|---|---|---|
| `word_count` | Populado no save | Calculado em `src/parsers/base.py` via split().len() — presente nos processed e unified |
| `token_count` | Populado nas CLIs | Claude Code (input+output), Gemini CLI (total), Codex nao tem. Web sources precisam de tokenizer |

Nota: campo `language` foi removido do schema (30/mar) — dataset quase todo em portugues, deteccao por mensagem nao agrega.

### Inconsistencias cross-plataforma (documentadas, nao bugs)

| Campo | Comportamento | Fontes afetadas | Nota |
|---|---|---|---|
| `account` | Sempre None | DeepSeek, Qwen, Perplexity | So uma conta por fonte, nunca setado. Se houver segunda conta, precisa ajustar parser |
| `mode` | Sempre None | NotebookLM | Nao se aplica (notebooks nao sao chat/search/research) |
| `model` (msg) | Extraido se disponivel | Claude.ai, Gemini, NotebookLM | Claude.ai extrai `msg.model` (pode ser None no export). Gemini e NotebookLM nao tem campo modelo no export |
| `model` (conv) | Sempre None | Claude.ai, Gemini, NotebookLM | Export nao inclui modelo |
| `content_types` | Varia por parser | Todos | Claude.ai: block types reais. ChatGPT/DeepSeek/Qwen/Gemini: sempre "text". NotebookLM: "text" ou "brief". Perplexity: sempre "text" |
| Timestamps msg | Thread-level, nao msg-level | Perplexity | Todas as msgs de um thread recebem `last_query_datetime`. Nao confiar pra analise temporal por mensagem |

### Edge cases corrigidos (30/mar)

| Parser | Edge case | Fix |
|---|---|---|
| DeepSeek | Fragments duplicados sobrescreviam anteriores | Concatena com `\n\n` em vez de sobrescrever |
| Gemini | conv_id podia colidir entre contas | Prefixo `{account}_` no conv_id |
| word_count | So existia no unified, processed tinha None | Calculado no `BaseParser.save()` |
| ChatGPT | `pending_tool` vazava pra msg errada | Reset ao encontrar user msg |
| NotebookLM | Chat sem conversa no inventario criava orfaos | Skip de UUIDs nao inventariados |
| Pipeline | `conversation_projects` nunca era mergeado | Suffix separado no merge |
| Pipeline | Delta merge mantinha `message_count` stale | Recontar apos merge + atualizar `updated_at` |

### Edge cases corrigidos (13/abr)

| Parser | Edge case | Fix |
|---|---|---|
| **Todos** | Timestamps salvos em **UTC naive** no parquet (valores sem microseg em gemini/qwen) em vez de BRT | `BaseParser._ts` normaliza ISO/epoch → `America/Sao_Paulo` naive. Usos diretos de `pd.Timestamp` nos parsers substituidos por `self._ts`. Ver `docs/research/timezone-fix-historico.md` |
| **Gemini acc-1** (pessoal) | 45/45 conversas exportadas com offset `+03:00` (Moscou) em vez de `-03:00` (BRT) — bug do scraper Playwright em uma conta especifica | Patch em `gemini.py::_fix_tz` troca `+03:00` → `-03:00` quando `account=pessoal`. Afeta conversas de mai/2025 — mar/2026 |
| **Claude Code** | Subagents em pastas `<uuid>/subagents/` **orfas** (parent JSONL ausente) eram **silenciosamente ignoradas** — parser so visitava a pasta se achasse o JSONL raiz primeiro. **1.713 subagents + 173 MB perdidos** em 354 sessoes. Range: **13/jan — 28/fev/2026**. Bug upstream do CC daquela epoca (corrigido por eles mar/2026) | Parser varre **todas** as pastas `<uuid>/subagents/` independente do raiz. Para parents orfas, reconstroi stub usando `~/.claude/usage-data/session-meta/<uuid>.json` (preserva `first_prompt`, timestamps, contagens). Stubs sinalizados no titulo: `[orphan parent — N msgs originais, JSONL perdido]`. Ver `docs/research/timezone-fix-historico.md` e `gemini-export-setup.md` (secao Claude Code orphan subagents) |

### Edge cases remanescentes (baixo risco)

| Parser | Edge case | Risco | Nota |
|---|---|---|---|
| Perplexity | URL vazia se slug e string vazia | Baixo | `slug=""` gera URL sem identificador. Nunca observado nos dados atuais |

---

## DeepSeek

- **Arquivo:** `data/raw/DeepSeek Data Mar 27 2026/conversations.json` (3.2MB)
- **Conversas:** 78
- **Periodo:** jan/2025 em diante (app lancado em 10/jan/2025, dados comecam em 29/jan)
- **Modelo:** sempre `deepseek-chat`

### Estrutura
- Lista de conversas, cada uma com `id`, `title`, `inserted_at`, `updated_at`, `mapping`
- Mensagens em arvore (`mapping`): cada no tem `parent`, `children`, `message`
- Role: `REQUEST` (user) / `RESPONSE` (assistant) — dentro de `fragments[].type`
- Conteudo: `fragments[].content`
- Timestamps: ISO string com timezone (+08:00)

### Metadados extras
- `files`: presente em 44 mensagens (PDFs, CSVs, PNGs, .ts, .css, .md)
- Referencia por `id` + `file_name`
- Sem contagem de tokens

### Mapeamento pro schema unificado
| DeepSeek | Schema |
|---|---|
| `conversation.id` | `conversation_id` = `deepseek_{id}` |
| `fragment.type = REQUEST` | `role = "user"` |
| `fragment.type = RESPONSE` | `role = "assistant"` |
| `message.model` | `model` |
| `fragment.content` | `content` |
| `message.inserted_at` | `created_at` |
| Tree traversal necessario | `sequence` |
| `files[].file_name` | `attachment_names` (JSON array) |

---

## Qwen

- **Arquivo:** `data/raw/Qwen Data March 26/Qwen Chat Export.json`
- **Conversas:** 110
- **Periodo:** a verificar no notebook de inventario
- **Modelos:** 9 modelos diferentes (qwen3-max, qwen3.5-plus, qwen3-32b, qwen3-235b-a22b, etc.)

### Estrutura
- Dict com `success`, `request_id`, `data` (lista de conversas)
- Cada conversa: `id`, `title`, `chat`, `created_at` (unix), `updated_at` (unix)
- Mensagens em `chat.messages` (lista) + `chat.history.messages` (dict por id)
- Role: `user` / `assistant` — ja no formato do schema
- Conteudo: campo `content` vazio no assistant, conteudo real em `content_list[].content`
- `content_list` separa fases: `thinking_summary` e `answer`
- Timestamps: unix timestamp (segundos)
- Arvore via `parentId` / `childrenIds`

### Metadados extras
- `files`: presente em 189 mensagens (imagens PNG principalmente)
- Referencia por `id`, `name`, `file_type`, `size`, `url`
- **Token usage por mensagem:** `content_list[].usage` com `input_tokens`, `output_tokens`, `total_tokens`, `reasoning_tokens`
- `reasoning_content`: campo separado pra chain-of-thought
- `chat_type`: `t2t` (text-to-text)
- `edited`: flag se mensagem foi editada
- `done`: flag se resposta foi concluida

### Mapeamento pro schema unificado
| Qwen | Schema |
|---|---|
| `conversation.id` | `conversation_id` = `qwen_{id}` |
| `message.role` | `role` (direto) |
| `message.model` | `model` |
| `content_list[-1].content` (fase answer) | `content` |
| `message.timestamp` | `created_at` (converter de unix) |
| Ordem na lista ou tree traversal | `sequence` |
| `files[].name` | `attachment_names` (JSON array) |

### Dados extras nao no schema v1 (preservar pra futuro)
- Token counts nativos (mais preciso que calcular depois)
- Thinking/reasoning separado da resposta
- Flag de edicao de mensagem

---

## Claude.ai

- **Arquivos:** `data/raw/Claude Data Mar 26 2026/` — conversations.json (292MB), memories.json, projects.json, users.json
- **Conversas:** 1.008 (991 com mensagens, 17 vazias)
- **Mensagens:** 24.947
- **Periodo:** nov/2024 a mar/2026
- **Modelo:** nao exportado nas mensagens (lacuna)

### Estrutura
- Lista de conversas, cada uma com `uuid`, `name`, `summary`, `created_at`, `updated_at`, `chat_messages`
- Mensagens em lista (nao arvore): cada msg tem `uuid`, `sender`, `content`, `attachments`, `files`
- Role: `human` (user) / `assistant`
- Conteudo: `content` e uma lista de blocks, cada um com `type` e `text`
- Content types: `text`, `tool_use`, `tool_result`, `token_budget`
- Timestamps: ISO string com timezone (UTC)

### Metadados extras
- **projects.json:** 85 projects nativos do Claude.ai com nome, descricao, docs. Util para tagging de conversation_projects.
- **memories.json:** memoria conversacional do Claude (5.211 chars) + 38 project memories. Resume o que o Claude aprendeu sobre o usuario.
- **attachments:** 1.338 mensagens com attachments (paste.txt com extracted_content)
- **files:** 2.544 mensagens com files (file_name)
- **citations:** presente nos content blocks
- **tool_use/tool_result:** artifacts e ferramentas usadas no Claude.ai

### Mapeamento pro schema unificado
| Claude.ai | Schema |
|---|---|
| `conversation.uuid` | `conversation_id` = `claude_{uuid}` |
| `sender = "human"` | `role = "user"` |
| `sender = "assistant"` | `role = "assistant"` |
| Nao disponivel | `model` (lacuna no export) |
| `content[].text` (type=text) | `content` |
| `message.created_at` | `created_at` |
| Indice na lista | `sequence` |
| `files[].file_name` + `attachments[].file_name` | `attachment_names` (JSON array) |

### Projetos nativos (extraido)
- **projects.json:** 82 projetos extraidos pra `claude_ai_project_metadata.parquet` (nome, descricao, system prompt, doc_count, doc_names)
- **Linkagem conv→projeto:** 385 conversas linkadas a 72 projetos em `claude_ai_conversation_projects.parquet` (tagged_by=claude_ai_native)
- **CSVs auxiliares:** `projects_inventory.csv` (85 proj do export Mar 26), `project_candidates.csv` (311 candidatos de alta confianca), `project_suggestions.csv` (991 sugestoes via NLP, 670 com match, confianca ~39-40%)
- **Pipeline:** `parse_projects()` no ClaudeAIParser le projects.json e gera parquet. Integrado no `run_pipeline.py`

### Dados extras nao no schema v1 (preservar pra futuro)
- Memories — analise qualitativa do que a AI "aprendeu"
- Citations nos content blocks
- tool_use/tool_result — artifacts criados
- Attachments com extracted_content (conteudo do arquivo inline)

---

## Perplexity

- **Arquivos:** `data/raw/Perplexity Data/perplexity-full-export.json`, `threads-index.json`
- **Conversas:** 78
- **Mensagens extraidas:** 340 (via DOM scraping)
- **Periodo:** ago/2024 a mar/2026
- **Modelos:** turbo (maioria), concise/copilot modes
- **Metodo de export:** scraper Playwright custom (baseado em simwai/perplexity-ai-export)

### Estrutura
- Lista de threads, cada um com metadados da API REST + mensagens extraidas do DOM
- Metadados da API: `uuid`, `slug`, `title`, `query_str`, `last_query_datetime`, `mode`, `display_model`, `query_count`, `search_focus`, `sources`, `first_answer`
- Mensagens extraidas: array de `{role, text}` — sem timestamps individuais
- Nao tem `created_at` por thread, apenas `last_query_datetime`

### Metadados extras
- `search_focus`: internet, writing, etc.
- `sources`: web, etc.
- `mode`: concise, copilot
- `query_count`: numero de queries por thread
- `first_answer`: preview da primeira resposta (JSON string)
- `social_info`: view_count, fork_count, like_count

### Mapeamento pro schema unificado
| Perplexity | Schema |
|---|---|
| `thread.uuid` | `conversation_id` = `perplexity_{uuid}` |
| `extracted_messages[].role = "user"` | `role = "user"` |
| `extracted_messages[].role = "assistant"` | `role = "assistant"` |
| `display_model` | `model` |
| `extracted_messages[].text` | `content` |
| `last_query_datetime` | `updated_at` (unica data disponivel) |
| Indice no array | `sequence` |

### Limitacoes
- Timestamps individuais por mensagem nao disponiveis (extração via DOM)
- `created_at` da conversa nao disponivel na API, so `last_query_datetime`
- Conteudo extraido via DOM pode ter formatação imperfeita vs original

---

## ChatGPT

- **Arquivo:** `data/raw/ChatGPT Data Mar 27 2026/chatgpt_all_conversations.json` (50.5MB)
- **Conversas:** 1.159
- **Mensagens:** 19.173 (7.462 user, 9.446 assistant, 2.265 tool)
- **Periodo:** dez/2022 a mar/2026
- **Modelos:** 20 modelos (text-davinci-002-render-sha: 543, gpt-4o: 330, gpt-5-2: 39, gpt-5: 30, o1-preview: 29, gpt-5-1: 19, o1: 15, gpt-4-5: 14, entre outros)
- **Projetos:** 48
- **Conta:** Plus (personal)
- **Metodo de export:** GPT2Claude Migration Kit v2.7 (bookmarklet open-source). Export oficial da OpenAI quebrado desde fev/2026.

### Estrutura (format_version 7, flat)
- Dict raiz com `export_date`, `tool`, `format_version`, `account`, `total_conversations`, `conversations`
- Cada conversa: `id`, `title`, `create_time`, `update_time`, `model`, `project`, `project_id`, `archived`, `memory_scope`, `is_do_not_remember`, `has_branches`, `_mapping_node_count`, `message_count`, `messages`
- Mensagens ja em lista flat (nao arvore): cada msg com `role`, `content`, `timestamp`, `model`
- Roles: `user`, `assistant`, `tool`
- Timestamps: mistos — float (unix) e string (ISO)
- Branches preservados via campo `alternatives` em mensagens com edits

### Metadados extras
- **48 projetos nativos** do ChatGPT com nome (campo `project`)
- `memory_scope`: global_enabled / project / null
- `is_do_not_remember`: flag de privacidade
- `has_branches`: indica edits/regeneracoes
- `_mapping_node_count`: tamanho original da arvore de nodes
- `archived`: flag de conversa arquivada
- `account`: plan_type, features (lista extensa de beta features)

### Mapeamento pro schema unificado
| ChatGPT | Schema |
|---|---|
| `conversation.id` | `conversation_id` = `chatgpt_{id}` |
| `message.role = "user"` | `role = "user"` |
| `message.role = "assistant"` | `role = "assistant"` |
| `message.role = "tool"` | `role = "system"` (ou campo separado) |
| `conversation.model` ou `message.model` | `model` |
| `message.content` | `content` |
| `message.timestamp` | `created_at` (converter: float=unix, string=ISO) |
| Indice na lista | `sequence` |
| `conversation.project` | `conversation_project` |

### Dados extras nao no schema v1 (preservar pra futuro)
- Projetos nativos (48) com nomes
- Tool calls (2.265 mensagens com role=tool)
- Branches/alternatives (edits e regeneracoes)
- Memory scope e do-not-remember flags
- Account features (beta flags)
- Mapping node count (complexidade original da conversa)

### Notas sobre completude
- **Viés de sobrevivência:** usuario deletou conversas ao longo do tempo, especialmente "perguntas rapidas" e uso pessoal. O que sobreviveu tende a ser profissional/intelectual.
- **Gap temporal:** mai/2024 a out/2025 tem menos atividade — possivelmente coincide com migracao para Claude.ai.
- **Exports manuais complementares:** 14 chats em Markdown em `/Users/mosx/Desktop/notion-projects/Organização Timline/GPT/` (jul-nov/2025) podem cobrir parte do gap.

### Fonte adicional perdida: Microsoft Copilot/Bing Chat
- Conta: hello.marlonlemes@outlook.com
- Dados de 2023 (primeiros usos de GPT-4 via Bing) **permanentemente perdidos** — Microsoft deleta apos 90 dias de retencao.

## Claude Code

- **Localizacao:** `~/.claude/projects/` (fonte live, nao snapshot estático)
- **Projetos:** 35
- **Sessoes:** 510 (+ 3.407 subagents)
- **Linhas JSONL:** 196.324
- **Periodo sessoes completas (live):** 24/fev/2026 a 26/mar/2026. 510 sessoes em `~/.claude/projects/`.
- **Backup encontrado:** `~/Desktop/local-workbench/My PROJECTS/Docs & Orgs/projects/`. 451 sessoes, 16/fev a 2/mar/2026. Contem 328 sessoes unicas nao presentes no live.
- **Total combinado:** 838 sessoes unicas, 16/fev a 26/mar/2026.
- **Periodo history.jsonl:** 30/nov/2025 a 26/mar/2026 (~4 meses). Registra cada prompt digitado (sem respostas), 10.094 entries.
- **Inicio do uso:** jan/2026 (diretorios de projeto criados em 13/jan, mas sessoes nao sobreviveram — nem no backup). Estimativa de sessoes perdidas abaixo.

### Estimativa de dados perdidos (jan/2026)

Baseado no `history.jsonl` que registra cada prompt desde nov/2025:

| Periodo | Prompts (history.jsonl) | Sessoes estimadas | Sessoes completas | Status |
|---|---|---|---|---|
| nov/2025 | 1 | 1 | 0 | Perdidas |
| dez/2025 | 308 | 8 | 0 | Perdidas |
| jan/2026 | 1.746 | 220 | 0 | Perdidas |
| fev/2026 | 3.002 | 333 | ~333 | Maioria recuperada (live + backup) |
| mar/2026 | 5.043 | 231 | ~231 | Live |
| **Total** | **10.100** | **793** | **838** | ~229 sessoes perdidas (nov-jan) |
- **Modelo:** claude-opus-4-6

### Estrutura
- Um diretorio por projeto (path do diretorio encodado como nome)
- Cada sessao e um arquivo JSONL ou diretorio com JSONL + subagents/
- Cada linha JSONL e um evento com `type`, `timestamp`, `sessionId`, `message`
- Types: user, assistant, system, progress, file-history-snapshot, queue-operation, custom-title, agent-name, worktree-state

### Metadados por evento
- `type`: user/assistant/system/progress
- `sessionId`: id da sessao
- `timestamp`: ISO string UTC
- `cwd`: diretorio de trabalho
- `gitBranch`: branch git ativa
- `version`: versao do Claude Code
- `parentUuid`: arvore de mensagens
- `permissionMode`: modo de permissoes
- `message.role`, `message.content` (text, tool_use, tool_result, thinking)
- `message.model`: modelo usado
- `message.usage`: tokens detalhados (input, output, cache_creation, cache_read)

### Metadados extras (mais ricos que qualquer outra fonte)
- **Tool calls completos:** nome da ferramenta, input, resultado
- **Thinking blocks:** raciocinio interno do modelo (com signature)
- **Token usage detalhado:** input, output, cache creation, cache read, service tier
- **File history snapshots:** estado dos arquivos modificados
- **Subagents:** sessoes de agentes despachados, com proprio JSONL
- **Git context:** branch, cwd por mensagem
- **Progress events:** streaming de tool calls

### Mapeamento pro schema unificado
| Claude Code | Schema |
|---|---|
| Diretorio do projeto | Derivar project name |
| `sessionId` | `conversation_id` = `claude_code_{sessionId}` |
| `type = "user"` | `role = "user"` |
| `type = "assistant"` | `role = "assistant"` |
| `message.model` | `model` |
| `message.content` (text blocks) | `content` |
| `timestamp` | `created_at` |
| Ordem no JSONL | `sequence` |
| Tool use blocks | `tool_events` (event_type, tool_name, etc.) |

### Status do parser

Parser completo (`src/parsers/claude_code.py`). Sessoes principais (human_ai) + subagents (ai_ai) com `parent_session_id`. Thinking, tokens, tool events extraidos. Snapshot incremental via `scripts/copy_cli_data.py` → `data/raw/Claude Code Data/`.

Numeros atuais (30/mar/2026): 404 sessoes human_ai + 1.767 subagents ai_ai = 2.171 conversas, 122k msgs, 80k tool events.

---

## Codex

- **Localizacao:** `~/.codex/sessions/` (fonte live)
- **Formato:** JSONL (1 evento/linha), organizado em year/month/day/rollout-*.jsonl
- **Sessoes:** 104
- **Periodo:** fev/2026-mar/2026
- **Modelo:** gpt-5.2-codex (via turn_context)
- **Conta:** OpenAI ChatGPT Plus (hello.marlonlemes@gmail.com)

### Estrutura

Dois canais paralelos de eventos: `event_msg` (user_message, agent_message, agent_reasoning, exec_command_end) e `response_item` (function_call, function_call_output, reasoning encrypted). Token counts absolutos NAO disponiveis (so rate_limits %).

### Status do parser

Parser completo (`src/parsers/codex.py`). agent_message como fonte primaria do assistente. exec_command_end enriquece tool events com duration e exit_code. Snapshot incremental via `scripts/copy_cli_data.py`.

Numeros atuais: 104 sessoes, 2.407 msgs, 5.889 tool events.

---

## Gemini CLI

- **Localizacao:** `~/.gemini/tmp/` (fonte live)
- **Formato:** JSON (1 arquivo/sessao), organizado por projeto
- **Sessoes:** 11
- **Periodo:** mar/2026
- **Modelo:** gemini-3-flash-preview
- **Conta:** hello.marlonlemes@gmail.com (OAuth)

### Estrutura

Sessao JSON com messages[] contendo tipos user, gemini, info, error. Mensagens gemini incluem thoughts (plaintext), tokens detalhados, model, e toolCalls inline com status.

### Status do parser

Parser completo (`src/parsers/gemini_cli.py`). Thoughts → thinking, tokens.total → token_count, toolCalls → tool_events. Projetos resolvidos via .project_root. Snapshot incremental via `scripts/copy_cli_data.py`.

Numeros atuais: 11 sessoes, 182 msgs, 86 tool events.

---

## Gemini

- **Arquivo (conversas):** `data/raw/Gemini Data/account-1/gemini-full-export.json` (2.6MB)
- **Arquivo (timestamps):** `data/raw/Gemini Data/account-1/MyActivity.html` (1.9MB, Google Takeout)
- **Conversas:** 80 (47 conta 1 + 33 conta 2)
- **Turnos:** 349 (230 + 119)
- **Interacoes no MyActivity:** 366 (241 conta 1 + 125 conta 2)
- **Timestamps matched:** 344/349 (98.6%)
- **Periodo:** mai/2025 — mar/2026
- **Modelo:** nao identificavel no export

### Como foi exportado
Combinacao de duas fontes (Gemini nao tem export nativo de conversas):
1. **Scraper Playwright** (`scripts/gemini-export.py`) — navega em cada conversa via DOM
2. **Google Takeout MyActivity** — timestamps exatos por prompt

Detalhes em `docs/research/gemini-export-setup.md`.

### Estrutura (scraper)
- Lista de conversas, cada uma com `index`, `href`, `title`, `url`, `message_count`, `messages`
- Cada mensagem: `turn_id`, `user` (texto), `model` (texto), `model_html` (HTML formatado)
- Sem timestamps no DOM — vem do MyActivity

### Estrutura (MyActivity)
- HTML com blocos `.outer-cell`, cada um com:
  - Texto do prompt (prefixado com "Prompted")
  - Timestamp: `Mar 23, 2026, 1:22:13 AM GMT-03:00`
  - Inicio da resposta do Gemini (pode estar truncada)

### Mapeamento pro schema unificado
| Gemini | Schema |
|---|---|
| `conv.href` (/app/{id}) | `conversation_id` = `gemini_{id}` |
| `message.user` | `role = "user"` |
| `message.model` | `role = "assistant"` |
| `message.model_html` | metadata (preservar) |
| MyActivity timestamp | `created_at` (cruzar por fuzzy match do prompt) |
| `conv.title` | `conversation_title` |

### Limitacoes
- Timestamps nao estao no DOM das conversas, so no MyActivity
- Conversas muito longas podem ter truncamento no lazy-loading
- Deep Research tem layout diferente, conteudo pode vir resumido
- Imagens geradas nao sao extraidas
- Sem distincao de modelo Gemini usado
- **Anexos perdidos**: turns em que o usuario cola imagem ou documento no primeiro prompt ficam como string curta. Caso conhecido: conversa `pessoal_4673fe8a21201b6d` (25/fev/2026) — user turn 1 deveria ter o rascunho v5 do post LinkedIn (~1.8k chars), foi exportado como 39 chars (so o cabecalho)
- **Timezone bug conta pessoal**: todas as 45 conversas da conta `pessoal` (hello.marlonlemes) exportam com offset `+03:00` em vez de `-03:00` BRT. Corrigido no parser via patch (`_fix_tz`). Ver historico completo em `docs/research/timezone-fix-historico.md`

---

## NotebookLM

- **Localizacao:** `data/raw/NotebookLM Data/` (4.7GB, 3 contas)
- **Notebooks:** 149 (90 pessoal + 48 trabalho + 11 more-design)
- **Mensagens de chat:** 114 (17 notebooks com chat history + 8 briefs como system message)
- **Guides (resumos AI):** 144 notebooks com guide_summary
- **Sources (docs uploadados):** 1.306 sources em 144 notebooks
- **Periodo:** jun/2024 a mar/2026
- **Modelo:** nao identificavel
- **Metodo de export:** inventario manual (markdown) + download Playwright (`scripts/notebooklm-download.py`)

### Como foi exportado
NotebookLM nao tem export nativo. Duas etapas:
1. **Inventario manual:** navegacao conta a conta, copiando titulo, datas, sources pra markdown (`docs/research/notebooklm-inventario*.md`)
2. **Download Playwright:** script que intercepta RPCs batchexecute pra extrair chat (khqZz), audio (gArtLc), notes (cFji9), guide (VfAZjd)

Detalhes em `docs/research/notebooklm-setup.md`.

### Estrutura por notebook (downloads)
Cada notebook e um diretorio UUID com:
- `notebook.json`: uuid, title, emoji, sources (uuid+name), guide (summary+questions)
- `chat.json` (17 notebooks): lista de mensagens {id, role, content, timestamp}
- `audio/`: .m4a (overviews), .md (briefs), .mp4 (videos), .pdf (slides), .png (infographics)

### Contas
| Conta | Notebooks | Com notebook.json | Com chat | Sources |
|---|---|---|---|---|
| hello.marlonlemes (pessoal) | 90 | 88 | 12 | 935 |
| marloonlemes (trabalho) | 48 | 48 | 2 | 265 |
| more.design | 11 | 11 | 3 | 106 |
| **Total** | **149** | **147** | **17** | **1.306** |

### Notebooks sem dados
- 2 sem `notebook.json`: notebooks compartilhados com acesso revogado (historia-tatuagem, untitled). Dirs criados mas vazios.
- 3 com `notebook.json` mas sem guide nem sources: notebooks criados vazios, nunca tiveram conteudo.
- 21 com pasta audio vazia: nunca tiveram conteudo gerado (overviews, briefs).

### Tabelas geradas
| Tabela | Rows | Conteudo |
|---|---|---|
| `notebooklm_conversations.parquet` | 149 | Metadados basicos (titulo, datas, account, url) |
| `notebooklm_messages.parquet` | 114 | Chat messages (17 notebooks) + 8 briefs (role=system, content_types=brief) |
| `notebooklm_guides.parquet` | 144 | guide_summary, source_count, source_names por notebook |
| `notebooklm_sources.parquet` | 1.306 | Uma linha por source (conversation_id, source_uuid, source_name) |

### Mapeamento pro schema unificado
| NotebookLM | Schema |
|---|---|
| `notebook.uuid` | `conversation_id` |
| `chat[].role` | `role` (user/assistant) |
| Nao disponivel | `model` |
| `chat[].content` | `content` |
| `chat[].timestamp` | `created_at` |
| Indice no array | `sequence` |
| `notebook.sources[].name` | `notebooklm_sources` (tabela auxiliar) |
| `notebook.guide.summary` | `notebooklm_guides` (tabela auxiliar) |

### Briefs como contexto
Notebooks com chat + brief (8/17): o brief (.md gerado pelo NotebookLM) e inserido como `sequence=0, role=system, content_types=brief` antes das mensagens de chat. Quando ha multiplos briefs, sao concatenados com separador `---`. Media de 2.417 palavras por brief.

### Dados extras nao no schema v1
- Audio files (130 .m4a, 17 .mp4, 23 .pdf, 21 .png)
- Guide questions (429 total, auto-geradas)
- Emoji por notebook (145/147)
- Conteudo original dos sources (PDFs/URLs uploadados — nao vieram no export)
