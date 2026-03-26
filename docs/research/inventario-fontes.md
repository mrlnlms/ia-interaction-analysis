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

**Status:** aguardando exploracao. Arquivo estimado em 250MB+.

## ChatGPT

**Status:** aguardando export.

## Claude Code

**Status:** aguardando exploracao. Sessoes em `~/.claude/` como JSONL.
