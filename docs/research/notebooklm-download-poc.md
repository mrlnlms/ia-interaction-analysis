# NotebookLM — POC de Download de Conteudo

Data: 30/mar/2026

## Contexto

O inventario do NotebookLM (147 notebooks, 3 contas) so capturou metadados — titulo, emoji, datas, numero de sources, UUID. O conteudo interno (chat, notas, audio) ficou de fora porque o scraper original (`notebooklm-py`) so listava notebooks.

Esta POC testou se e possivel extrair o conteudo completo de dentro dos notebooks via intercepacao de requests da API interna do Google.

## Abordagem

Playwright com `headless=false`, autenticado via `~/.notebooklm/storage_state.json`. O script:

1. Navega ate o notebook (`https://notebooklm.google.com/notebook/{uuid}`)
2. Intercepta todas as responses HTTP que contem `batchexecute` na URL
3. Clica nas tabs (Sources, Chat, Audio Overview) pra provocar requests adicionais
4. Salva os payloads JSON pra analise

O frontend do NotebookLM usa a API `/_/LabsTailwindUi/data/batchexecute` do Google, com RPCs identificados pelo parametro `rpcids`.

## Mapa de RPCs descoberto

| rpcid | Conteudo | Tamanho tipico | Quando carrega |
|---|---|---|---|
| `rLM1Ne` | Metadados do notebook aberto (titulo, sources, emoji, timestamps) | ~1KB | Ao abrir o notebook |
| `wXbhsf` | Lista completa de todos os notebooks da conta (com sources de cada) | ~211KB | Ao abrir o notebook |
| `khqZz` | **Chat history** — pares pergunta/resposta com timestamps e citations | 142B vazio, ~325KB com conteudo | Ao abrir o notebook |
| `gArtLc` | **Audio Overviews** — metadados + URLs de download | 144B vazio, ~82KB com conteudo | Ao abrir / clicar Audio Overview |
| `VfAZjd` | **Notebook Guide** — resumo gerado automaticamente + perguntas sugeridas | ~2KB | Ao abrir o notebook |
| `cFji9` | **Notes/Mind maps** — notas criadas pelo usuario ou geradas | 170B vazio, ~5KB com conteudo | Ao abrir o notebook |
| `sqTeoe` | Templates de audio disponiveis (Deep Dive, Brief, Critique, Debate) | ~3KB | Ao abrir o notebook |
| `ub2Bae` | Notebooks de exemplo do Google (nao do usuario) | ~354KB | Ao abrir o notebook |
| `R7cb6c` | Status dos audios do notebook | ~466B | Ao clicar Audio Overview |
| `JFMDGd` | Info da conta (email, nome, avatar) | ~324B | Ao abrir o notebook |
| `ZwVcOc` | Config do notebook (limites, idioma) | ~249B | Ao abrir o notebook |
| `hPTbtc` | ID interno (session?) | ~187B | Ao abrir o notebook |
| `ozz5Z` | UI/subscription info | ~1KB | Ao abrir o notebook |
| `e3bVqc` | Vazio (purpose desconhecido) | ~144B | Ao abrir o notebook |
| `khqZz` | Vazio quando nao tem chat | ~142B | Ao abrir o notebook |

## Formato dos dados

### Chat (`khqZz`)

Array de mensagens. Cada mensagem:
- `[0]` — UUID da mensagem
- `[1]` — Timestamp `[unix_seconds, nanoseconds]`
- `[2]` — Role: `1` = user, `2` = assistant
- `[4][0][0]` — Conteudo em markdown (com tabelas, LaTeX, citacoes `[1-5]`)
- `[4][1]` — Metadados de citacao (source offsets, confidence scores)

As mensagens vem em pares (assistant, user) em ordem reversa (mais recente primeiro).

### Audio Overviews (`gArtLc`)

Array de audios. Cada audio:
- `[0]` — UUID do audio
- `[1]` — Titulo
- `[2]` — Tipo: `1`=Deep Dive, `2`=Brief, `3`=Critique, `4`=Debate, `7`/`8`=Custom
- `[3]` — Lista de source UUIDs usados
- `[4]` — Status: `3` = completo
- URL de audio em campo variavel (string contendo `lh3.googleusercontent.com/notebooklm/`)
- Briefs (tipo 2) tem conteudo markdown em `[7][0]` ao inves de audio
- `[10]` e `[15]` — Timestamps de criacao/atualizacao

**Download do audio:**
A URL `lh3.googleusercontent.com` faz 3 redirects:
1. `lh3.googleusercontent.com` → 302 → `lh3.google.com/rd-notebooklm/`
2. `lh3.google.com` → 302 → `lh3.googleusercontent.com/rd-notebooklm/`
3. `lh3.googleusercontent.com` → 302 → `rr*---sn-*.googlevideo.com/videoplayback`

A URL final serve `audio/mp4` (M4A). Requer cookies de autenticacao Google em todos os hops. Playwright com storage state resolve. `urllib` direto nao funciona (cai em pagina de login).

### Notebook Guide (`VfAZjd`)

- `[0][0][0]` — Resumo gerado automaticamente (markdown, ~500-1000 chars)
- `[0][1]` — Perguntas sugeridas: array de `[pergunta_display, prompt_completo]`

### Notes (`cFji9`)

Array de notas. Cada nota:
- `[0]` — UUID
- `[1]` — Conteudo (pode ser JSON de mind map com estrutura hierarquica `{name, children}`)

## Resultados dos testes

Notebook testado: "A Geometria do Dialogo" (`71d75656-5e55-4d8d-9150-c35681600989`) — 4 sources, 8 chats, 8 audios, 1 mind map.

| Tipo | Status | Formato | Tamanho |
|---|---|---|---|
| Chat history (4 pares Q&A) | **OK** | Markdown com timestamps | 2.4KB |
| Notebook Guide | **OK** | Resumo + 3 perguntas | 1.2KB |
| Mind map | **OK** | JSON hierarquico | 5KB |
| Audio Overview (Deep Dive) | **OK** | M4A (MPEG v4) | 1.5MB |
| Sources list | **OK** | JSON com UUIDs e nomes | 360B |
| Sources content | **Nao testado** | Uploads do usuario (PDFs, txts) | — |

Notebooks vazios (so upload, sem interacao) retornam `khqZz` e `cFji9` com arrays vazios `[]`.

## Requisitos pra extracao em escala

1. **Playwright + Chromium** — necessario pra autenticacao e download de audio
2. **Storage state** por conta Google — `~/.notebooklm/storage_state.json` (uma conta por vez)
3. **`wait_until="domcontentloaded"`** no `page.goto` — `networkidle` nunca resolve (Google Analytics nunca para)
4. **Clicar em tabs** pra provocar requests adicionais (Sources, Chat, Audio Overview)
5. **Timeout generoso** pra download de audio (120s — 3 redirects + download)

## Script da POC

`scripts/notebooklm-poc.py` — intercepta requests de um notebook e salva JSON com todos os payloads. Uso:

```bash
python scripts/notebooklm-poc.py                    # notebook default
python scripts/notebooklm-poc.py <uuid>              # notebook especifico
```

## Proximos passos

- [ ] Definir estrutura de pastas (diferente dos outros parsers — tem audio, mind maps, sources)
- [ ] Script de download em escala (iterar todos os 147 notebooks)
- [ ] Tratar multiplas contas (trocar storage state entre contas)
- [ ] Parser pra integrar chat do NotebookLM no schema unificado (message_count > 0)
- [ ] Decidir se audio fica em `data/raw/` ou separado (pode ser grande — 8 audios x 1.5MB x 147 notebooks = ~1.7GB estimado)
