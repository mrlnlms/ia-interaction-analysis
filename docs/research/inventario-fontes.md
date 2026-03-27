# Inventario de Fontes de Dados

Documento vivo. Atualizado conforme novas fontes sao exploradas.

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

### Dados extras nao no schema v1 (preservar pra futuro)
- Projects nativos (85) — mapear pra conversation_projects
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
| Tool use blocks | `claude_code_events` (event_type, tool_name, etc.) |

### Dados extras nao no schema v1 (preservar pra futuro)
- Thinking blocks (raciocinio interno)
- Token usage detalhado por mensagem
- File history snapshots
- Subagent sessions (recursivo)
- Git branch/cwd context
- Progress events (streaming)

### Nota sobre fonte live
Diferente das outras fontes (exports estaticos), os dados do Claude Code estao em `~/.claude/` e crescem conforme uso. Para reprodutibilidade, considerar criar snapshot em `data/raw/` em momento futuro.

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
