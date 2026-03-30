# NotebookLM — Setup e Extração de Dados

## O que é

NotebookLM é uma ferramenta do Google para pesquisa e síntese com AI. Diferente dos chatbots (Claude, GPT, DeepSeek, Qwen), a interação não é conversacional — o usuário alimenta fontes (PDFs, textos, URLs) e a AI sintetiza, responde perguntas e gera resumos sobre esse material.

No contexto deste estudo, NotebookLM representa uma **lente de uso diferente**: curadoria e aprofundamento tematico, não conversa livre.

## Dados disponíveis

O NotebookLM nao oferece export nativo. Os dados sao extraidos via Playwright (browser automation) usando a lib `notebooklm-py`.

### O que conseguimos extrair (via scraping da pagina)
- Titulo do notebook
- Emoji
- Data de criação
- Numero de sources
- UUID (ID interno)
- Link direto (`https://notebooklm.google.com/notebook/{uuid}`)

### O que NÃO conseguimos extrair (ainda)
- Conteudo das fontes adicionadas (os uploads originais do usuario)

### O que conseguimos extrair (POC 30/mar/2026)
Via intercepacao de requests `batchexecute` com Playwright. Detalhes em `notebooklm-download-poc.md`.
- Historico de perguntas/respostas (chat) com timestamps e citations
- Audio Overviews (M4A via googlevideo.com, requer auth)
- Notebook Guide (resumo automatico + perguntas sugeridas)
- Notes e Mind maps (JSON hierarquico)

### Limitacoes
- Sem API oficial — depende de scraping, pode quebrar
- Autenticacao via browser (storage state do Playwright)
- Uma conta Google por vez no storage state

## Setup

### Dependencias
```bash
pip install "notebooklm-py[browser]"
playwright install chromium
```

### Autenticacao
```bash
notebooklm login
```
Abre browser, usuario loga com Google, pressiona ENTER. Salva estado em `~/.notebooklm/storage_state.json`.

### Trocar de conta Google
O storage state so suporta uma conta por vez. Para extrair de outra conta:
```bash
# 1. Backup da conta atual
cp ~/.notebooklm/storage_state.json ~/.notebooklm/storage_state.json.backup

# 2. Login com outra conta
notebooklm login

# 3. Extrair dados da outra conta

# 4. Restaurar conta original
cp ~/.notebooklm/storage_state.json.backup ~/.notebooklm/storage_state.json
```

Backup atual: `~/.notebooklm/storage_state.json.backup` (conta `hello.marlonlemes@gmail.com`)

## Extração de inventario

O script de extração usa Playwright para:
1. Abrir NotebookLM com storage state salvo
2. Scroll para carregar todos os notebooks
3. Capturar response da API interna (`batchexecute`)
4. Parsear UUIDs, titulos, timestamps e emojis do response
5. Gerar tabela markdown com links

O script esta embutido nos notebooks de inventario. Para referencia, o projeto original que implementou o pipeline YouTube+NotebookLM esta em:
```
~/Desktop/local-workbench/My PROJECTS/Docs & Orgs/Claude files & resources/yt-nblm-skill/
```

## Contas Google

| Conta | Status | Notebooks |
|---|---|---|
| hello.marlonlemes@gmail.com | Extraida (90 notebooks) | `docs/research/notebooklm-inventario.md` |
| marloonlemes@gmail.com | Extraida (46 notebooks) | `docs/research/notebooklm-inventario-marloonlemes.md` |
| marlon.lemes@more.design | Extraida (11 notebooks) | `docs/research/notebooklm-inventario-more-design.md` |
| **Total** | **147 notebooks** | |

## Extracao completa (30/mar/2026)

Download de conteudo completo via `scripts/notebooklm-download.py`. Detalhes em `notebooklm-download-poc.md`.

| Conta | Notebooks | Chats | Binarios | Tamanho |
|---|---|---|---|---|
| hello.marlonlemes | 90 | 12 | 118 | 3.2GB |
| marloonlemes | 48 | 2 | 39 | 896MB |
| more.design | 11 | 3 | 27 | 594MB |
| **Total** | **149** | **17** | **184** | **4.7GB** |

Binarios incluem: audio M4A (Deep Dive, Debate, Critique), video MP4, slides PDF, infograficos PNG, briefs MD.

## Mapeamento pro projeto

NotebookLM nao entra no schema unificado de conversas (nao e conversacional). Mas e relevante como:
- **Fonte complementar** para tagging de projetos (`conversation_projects`) — notebooks sobre "Churn Smiles" indicam que conversas no mesmo periodo sobre churn sao do mesmo projeto
- **Lente de analise** — cruzar datas de criacao de notebooks com atividade nos chatbots (padrao: conversa → notebook → conversa refinada?)
- **Metadado temporal** — o que o usuario estava estudando/trabalhando em cada periodo
- **Chat com AI** — 17 notebooks tem historico de perguntas/respostas, integravel no schema unificado
