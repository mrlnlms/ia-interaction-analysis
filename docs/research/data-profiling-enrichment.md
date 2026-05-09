# Data Profiling e Enrichment — Registro de processo

Data: 01/abr/2026
Sessao: reconstrucao do template de data-profile + pipeline de enrichment para 4 campos

---

## 1. Contexto

O estudo longitudinal N=1 de interacao humano-AI possui ~7.700 conversas e ~297.000 mensagens de 12 fontes distintas (Claude.ai, ChatGPT, Qwen, DeepSeek, Perplexity, Gemini, NotebookLM, Grok, Kimi, Claude Code, Codex, Gemini CLI). Cada fonte exporta dados de maneiras diferentes — alguns campos vem preenchidos, outros nao, e a cobertura varia drasticamente entre plataformas.

Antes de qualquer analise, era necessario (a) entender a estrutura dos dados e suas lacunas, e (b) tratar essas lacunas de forma documentada e reproduzivel.

## 2. Data Profiling — o que e e o que fizemos

Data profiling e o processo de examinar os dados para entender sua estrutura, completude e qualidade. Nao e analise exploratoria (EDA) — e o passo anterior: saber *o que se tem* antes de perguntar *o que os dados dizem*.

### 2.1 Template reconstruido do zero

O template anterior (`_template.qmd`) tinha 15 secoes pre-definidas com graficos e tabelas fixas. O problema: nao deixava claro o schema, nao mostrava cobertura por campo, e nao conectava lacunas a tratamentos.

O novo template foi construido bloco a bloco, seguindo principios de literate programming:

**Secao 1 — Dados disponiveis**

- Dicionario de campos (`conversations`) com tipo, descricao e **cobertura dinamica** (calculada via query, nao hardcoded)
- Amostra diversificada: em vez de `LIMIT 5` por data, CTEs que buscam casos representativos de cada variacao (com/sem projeto, com/sem modelo, conversa longa/curta, subagent)

**Secao 2 — Diagnostico de cobertura**

Secoes condicionais que so aparecem quando ha lacunas no campo:

- **2.1 Title** — com grafico temporal (stacked bar), perfil comparativo (com vs sem titulo), link pro notebook de enrichment, e de/para pos-enrichment
- **2.2 Model** — cobertura em conversations vs messages, modelos encontrados, de/para
- **2.3 Account** — cobertura e de/para
- **2.4 Mode** — cobertura, modos existentes, de/para

Cada bloco segue o padrao: diagnostico → callout com link pro enrichment → tabela de/para mostrando antes e depois.

### 2.2 Arquitetura

O template e um unico arquivo `.qmd` incluido por 18 stubs (um por fonte + consolidados). Cada stub define suas variaveis (`SOURCE_KEY`, `SOURCE_FILTER`, `NOTEBOOK_TITLE`, `COLOR`) e o template se adapta automaticamente. Os blocos condicionais fazem com que fontes com 100% de cobertura num campo nao mostrem a secao de diagnostico correspondente.

## 3. Data Enrichment — estrategias aplicadas

Enrichment e o processo de preencher campos ausentes usando informacao disponivel em outros campos, tabelas, ou fontes externas. Diferente de imputacao estatistica, aqui cada inferencia e documentada caso a caso.

Os dados enriched vivem em `data/curated/` (parquets separados, nunca sobrescrevem o pipeline).

### 3.1 Title — 471 conversas tratadas

**Notebook:** `notebooks/enrichment/01-title-generation.qmd`

| Estrategia | Fonte | N | Descricao |
|---|---|---|---|
| Flag deleted | Claude.ai | 175 | Conversas deletadas pelo usuario — export preservou tombstone (registro sem conteudo). Titulo sintetico `[deleted-001]` a `[deleted-175]` |
| LLM-assisted | Gemini CLI | 9 | Titulos gerados com apoio de LLM a partir do par user+assistant dos primeiros turnos |
| Derived from project+intent | Codex | 104 | Nome do projeto (extraido do path) + intencao classificada por keywords no prompt |
| Derived from project+intent | Claude Code (content) | 36 | Mesma logica para sessoes com conteudo |
| Derived from thinking | Claude Code (thinking) | 147 | Sessoes onde `content` era vazio mas `thinking` tinha a intencao do usuario |

**Achado importante:** 147 sessoes do Claude Code pareciam "vazias" (content vazio, word_count=0). Ao inspecionar **todos os campos** da mensagem, o campo `thinking` continha a intencao completa do usuario (ex: "The user wants to add colored highlights on top of text in the Obsidian editor"). O campo `content` era vazio porque a sessao foi cancelada antes da resposta, mas o thinking block ja tinha processado o prompt.

**Achado etnografico:** 175 conversas do Claude.ai tinham registros completos (timestamps, message_count, URLs) mas conteudo vazio em todas as mensagens. Os links levam a paginas inexistentes. O export da Anthropic preserva o "tombstone" de conversas deletadas — o registro de que existiram, sem o conteudo. Isso se distribui uniformemente ao longo de 17 meses, sugerindo pratica recorrente de deletion.

### 3.2 Model — 3.505 conversas tratadas

**Notebook:** `notebooks/enrichment/02-model-enrichment.qmd`

Quatro estrategias complementares, aplicadas em cascata:

| Estrategia | N | Descricao |
|---|---|---|
| **Lookup bidirecional** | 2.165 | Quando o modelo existe na tabela de messages mas nao em conversations (ou vice-versa), herda-se o mais frequente. Principal beneficiario: Claude Code (model nas messages, nao em conversations) |
| **Inferencia por vizinhanca** | 103 | Para conversas isoladas sem model, usar o modelo da conversa mais proxima temporalmente. Aplicado a Qwen (2), Perplexity (1), Gemini CLI (1), ChatGPT (99) |
| **Inferencia por data de lancamento** | 1.088 | Cruzar data de criacao com timeline publica de lancamento de modelos. Aplicado a Claude.ai (997), Gemini (82), Claude Code restantes (9) |
| **Platform default** | 149 | Placeholder `notebooklm_default` para plataformas sem historico publico de modelos |

**Refinamento: split por preferencia declarada**

Para Claude.ai apos o lancamento do Opus (out/2025), o usuario declarou usar ~2/3 Opus e ~1/3 Sonnet. Para Gemini apos o 2.5 Pro (mar/2025), ~3/4 Flash e ~1/4 Pro. A atribuicao foi feita por split aleatorio com seed fixa para reproducibilidade, documentando a proporcao e a justificativa.

**Cobertura:** de 29.4% para 100%.

### 3.3 Account — 4.739 conversas tratadas

Apenas Gemini (2 contas) e NotebookLM (3 contas) exportam o campo `account`. Todas as outras fontes sao de conta unica. Tratamento direto: preencher com o identificador da conta principal (`hello`, `pessoal`, `trabalho` conforme a fonte).

**Cobertura:** de 4.6% para 100%.

### 3.4 Mode — 169 conversas tratadas

**Notebook:** `notebooks/enrichment/03-mode-enrichment.qmd`

| Estrategia | Fonte | N | Descricao |
|---|---|---|---|
| Platform type | NotebookLM | 149 | Produto RAG — recebe `mode = rag` |
| Content analysis | ChatGPT | 17 | Conversas textuais comuns → `chat` |
| Content analysis | ChatGPT | 2 | Prompts pedindo pesquisa profunda com fontes → `research` |
| Content analysis | ChatGPT | 1 | Prompt pedindo levantamento com busca web → `search` |

A classificacao das 20 conversas do ChatGPT foi feita analisando o conteudo real (primeiro prompt + primeira resposta), nao por vizinhanca. Dois casos tinham titulos sugestivos ("Pesquisa Profunda") que foram confirmados pelo conteudo.

**Cobertura:** de 96.6% para 100%.

## 4. Principios que emergiram

### 4.1 Mostrar dados antes de interpretar

Conclusoes prematuras baseadas em subconjuntos de campos levaram a erros. O caso das 147 sessoes "vazias" do Claude Code (que tinham conteudo no campo `thinking`) so foi descoberto ao inspecionar todos os campos. Regra: `SELECT *` antes de qualquer afirmacao.

### 4.2 Enrichment documentado, nao automatizado

Cada inferencia esta registrada num notebook Quarto com os dados que a justificam. Nao e um script que roda silenciosamente — e um documento que mostra o raciocinio, as alternativas consideradas, e as decisoes tomadas. Isso e essencial pra um estudo autoetnografico onde o pesquisador e tambem o sujeito.

### 4.3 Cascata de estrategias

Nenhuma estrategia unica resolve tudo. O enrichment de model usou 4 estrategias diferentes, cada uma cobrindo um subconjunto do gap. A ordem importa: lookup primeiro (mais confiavel), depois vizinhanca, depois data de lancamento, depois placeholder.

### 4.4 Separacao entre dados parseados e curados

Dados do pipeline (`data/processed/`, `data/unified/`) sao recalculaveis a qualquer momento. Dados curados (`data/curated/`) sao resultado de decisoes humanas documentadas e nunca sao sobrescritos pelo pipeline. Os notebooks de enrichment geram parquets em `data/curated/` que podem ser mergeados com o unified na hora da analise.

## 5. Artefatos produzidos

| Artefato | Caminho | Descricao |
|---|---|---|
| Template data-profile | `notebooks/data-profile/_template.qmd` | Template reconstruido com schema, cobertura e diagnostico condicional |
| Backup do original | `notebooks/data-profile/_template_backup.qmd` | Template anterior (15 secoes) preservado |
| Enrichment titles | `notebooks/enrichment/01-title-generation.qmd` | 471 titulos gerados/inferidos |
| Enrichment models | `notebooks/enrichment/02-model-enrichment.qmd` | 3.505 modelos inferidos |
| Enrichment modes | `notebooks/enrichment/03-mode-enrichment.qmd` | 169 modos inferidos |
| Parquet titles | `data/curated/generated_titles.parquet` | conversation_id, generated_title, method |
| Parquet models | `data/curated/enriched_models.parquet` | conversation_id, model_enriched, method |
| Parquet accounts | `data/curated/enriched_accounts.parquet` | conversation_id, account_enriched, method |
| Parquet modes | `data/curated/enriched_modes.parquet` | conversation_id, mode_enriched, method |

## 6. Estado atual e proximo passo

### Campos tratados (sessao 01/abr/2026)
- **title**: 471 conversas → 100% (4 estrategias)
- **model**: 3.505 conversas → 100% (4 estrategias com split declarado)
- **account**: 4.739 conversas → 100% (single account)
- **mode**: 169 conversas → 100% (platform type + content analysis)

### Proximo: enrichment de `project`

O campo `project` e o mais complexo. Tres situacoes distintas:

- **CLIs (Claude Code, Codex)**: tem path completo (`/Users/mosx/Desktop/projeto`) — precisa normalizar pra nome do projeto
- **Claude.ai**: 82 projetos nativos com 385 conversas linkadas em `conversation_projects.parquet`, mas 612 conversas sem projeto
- **ChatGPT**: 48 projetos nativos com 1.042 conversas linkadas
- **Outras fontes** (Qwen, DeepSeek, Perplexity, Gemini, NotebookLM, Gemini CLI): sem campo project

Seguir o mesmo fluxo iterativo: consolidado (diagnostico + link) → notebook de enrichment (caso a caso) → de/para no consolidado.

### Depois de project
- Adicionar blocos ao template: timeline temporal, duracao/turnos, roles, tamanho de mensagens, modelos, tipos de conteudo (secoes 2-15 do template original)
- Enriquecer a tabela de `messages` (o foco ate agora foi `conversations`)
- Integrar `data/curated/` no fluxo de consulta do DuckDB (view que faz LEFT JOIN automatico)
