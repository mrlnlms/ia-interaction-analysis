# Gemini Export Setup

## Visão geral

O Gemini não oferece export nativo de conversas (Google Takeout só exporta Gems e Scheduled Actions, não chats). A solução combina duas fontes:

1. **Scraper Playwright** (`scripts/gemini-export.py`) — extrai conteúdo completo das conversas (user + model) via DOM
2. **Google Takeout MyActivity** — fornece timestamps exatos por prompt (241 interações com data/hora)

## Dados coletados

### Conta 1 (mrlnlms@gmail.com ou similar)

| Arquivo | Conteúdo |
|---|---|
| `data/raw/Gemini Data/account-1/gemini-full-export.json` | 47 conversas, conteúdo completo |
| `data/raw/Gemini Data/account-1/conversations-index.json` | Índice (href + título) |
| `data/raw/Gemini Data/account-1/MyActivity.html` | 241 interações com timestamps |

### Conta 2 (pendente)

Rodar o mesmo processo com `--account 2`.

## Como rodar

### Pré-requisitos

```bash
source .venv/bin/activate
# Playwright já instalado (usado no scraper do Perplexity)
```

### Passo 1 — Login (uma vez por conta)

```bash
python scripts/gemini-login.py --account 1
# Abre browser → loga no Gmail/Gemini → fecha o browser
# Perfil salvo em .storage/gemini-profile-1/

python scripts/gemini-login.py --account 2
# Idem pra segunda conta
```

### Passo 2 — Export

```bash
python scripts/gemini-export.py --account 1
python scripts/gemini-export.py --account 2
```

O script:
1. Abre sidebar, scrolla até carregar todas as conversas
2. Coleta links + títulos via `a[data-test-id="conversation"]`
3. Navega em cada URL (`gemini.google.com/app/{id}`)
4. Scrolla para cima dentro da conversa para carregar mensagens lazy-loaded
5. Extrai pares user/model do DOM
6. Salva JSON

### Passo 3 — Timestamps (Google Takeout)

1. Acessar [takeout.google.com](https://takeout.google.com)
2. Desmarcar tudo, marcar **"My Activity"** → filtrar por **Gemini Apps**
3. Exportar, baixar zip
4. Copiar `Takeout/My Activity/Gemini Apps/MyActivity.html` para `data/raw/Gemini Data/account-{N}/`

### Troubleshooting

- **Browser não abre / "profile locked"**: matar processos Chrome for Testing e limpar locks:
  ```bash
  pkill -f "Google Chrome for Testing"
  rm -f .storage/gemini-profile-1/SingletonLock
  ```
- **Sidebar não carrega todas as conversas**: o script scrolla até o spinner desaparecer. Se não funcionar, aumentar `max_scrolls` no `discover_conversations()`.
- **Timeout no goto**: o script usa `domcontentloaded` (não `networkidle`) porque o Gemini nunca para de fazer requests.

## Estrutura do JSON exportado

```json
[
  {
    "index": 0,
    "href": "/app/358b441677cc91c7",
    "title": "Análise do Projeto Obsidian Qualia Coding",
    "url": "https://gemini.google.com/app/358b441677cc91c7",
    "message_count": 1,
    "messages": [
      {
        "turn_id": "7c931820fa84911a",
        "user": "ola! queria que...",
        "model": "Parabéns pelo lançamento!...",
        "model_html": "<p>Parabéns...</p>"
      }
    ]
  }
]
```

## Metadados do MyActivity (HTML)

Cada interação no HTML do Takeout contém:
- Texto do prompt (início, pode estar truncado em prompts longos)
- Timestamp exato: `Mar 23, 2026, 1:22:13 AM GMT-03:00`
- Início da resposta do Gemini

### Link entre as fontes

O cruzamento será feito pelo **texto do prompt** (fuzzy match dos primeiros ~50 chars) para associar timestamps do MyActivity às conversas do scraper. O parser do Gemini (`src/parsers/gemini.py`) será responsável por essa junção.

## Passo 4 — Merge de timestamps

```bash
python scripts/gemini-merge-timestamps.py --account 1
python scripts/gemini-merge-timestamps.py --account 2
```

O script:
1. Parseia o MyActivity.html (timestamps + início dos prompts)
2. Cruza com as conversas do scraper por fuzzy match (primeiros 25-60 chars do prompt normalizado)
3. Interpola timestamps faltantes usando forward/backward fill dos vizinhos na conversa
4. Salva `gemini-enriched.json` (arquivo final) e `match-report.txt`

### Resultados típicos (conta 1)
- Match direto: ~86% (prompts com texto suficiente)
- Interpolado: ~13% (prompts curtos/vazios que eram imagens/arquivos)
- Total: ~99% dos turnos com timestamp
- Sem timestamp: ~1% (conversas single-message sem match)

### Por que não é 100%
- Prompts muito curtos ("sim", "MDS", "") não matcham porque o MyActivity tem o mesmo texto mas sem contexto pra diferenciar de outros prompts iguais
- Prompts que eram só imagem/arquivo aparecem vazios no scraper
- A interpolação resolve a maioria: se a msg anterior e a próxima têm timestamp, propaga

## Limitações conhecidas

- **Conversas com cap de mensagens**: o scroll para cima resolve a maioria, mas conversas muito longas podem ainda ter truncamento
- **Deep Research**: conversas que usaram "Deep Research" do Gemini têm layout diferente; o conteúdo completo da pesquisa pode não ser capturado
- **Imagens geradas**: não são extraídas (apenas texto)
- **Timestamps**: não estão no DOM das conversas, vêm exclusivamente do MyActivity
- **Sem distinção de modelos**: não sabemos qual modelo Gemini foi usado em cada conversa
