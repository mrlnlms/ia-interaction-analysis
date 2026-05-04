# Como funciona o pipeline de dados

Este documento descreve o processo completo de coleta, padronização e organização dos dados de interação com plataformas de inteligência artificial. O objetivo é transformar exportações brutas de 13 fontes diferentes em uma base unificada que permita análise comparativa.

## O problema

Cada plataforma de AI armazena e exporta conversas de um jeito diferente. O ChatGPT exporta um JSON gigante com todas as conversas juntas. O Claude.ai exporta outro JSON, mas com estrutura completamente diferente. O Gemini nem tem export nativo — os dados precisaram ser extraídos do navegador. O NotebookLM é ainda mais peculiar: parte dos dados veio de inventários manuais em markdown, parte de downloads automatizados via Playwright.

Se você quer comparar como se conversa em cada plataforma, precisa primeiro falar a mesma língua. Esse pipeline é o tradutor.

## Visão geral

O processo tem três etapas:

1. **Coleta** — baixar ou extrair os dados de cada plataforma
2. **Padronização** — converter cada formato proprietário em um formato comum
3. **Unificação** — juntar tudo em uma base única, pronta pra análise

```
Dados brutos (13 formatos) → Parsers (13 tradutores) → Parquet padronizado → Base unificada
```

## Etapa 1: Coleta

Cada plataforma tem seu próprio processo de exportação. Algumas são simples, outras exigiram engenharia reversa.

### Exportações diretas

**ChatGPT** — Duas fontes complementares. A principal vem de uma extensão de navegador (GPT2Claude Migration Kit) que exporta todas as conversas em JSON. A segunda é o export oficial da OpenAI, que paradoxalmente não inclui as conversas — mas traz arquivos uploadados, imagens geradas pelo DALL-E e dados financeiros. As duas fontes se complementam.

**Claude.ai** — Export direto pela plataforma da Anthropic. Dois snapshots foram feitos (26 e 30 de março de 2026) pra capturar conversas que aconteceram entre os dois exports. O segundo export também trouxe os metadados de projetos (nome, descrição, system prompts, documentos anexados).

**DeepSeek** — Export direto em JSON. Formato com estrutura de árvore (cada mensagem aponta pra mensagem-pai), o que exigiu lógica especial pra reconstruir a ordem da conversa.

**Qwen** — Export direto em JSON. Similar ao DeepSeek na estrutura de árvore, com a particularidade de ter timestamps e contadores de tokens embutidos por mensagem.

**Perplexity** — Export via interface. Inclui modos diferentes de busca (copilot, research, chat) e o modelo usado em cada thread.

### Exportações que exigiram engenharia

**Gemini** — Não tem botão de export. Os dados foram extraídos usando um scraper Playwright que navegou pelo histórico de conversas no navegador. Os timestamps vieram cruzando com o Google MyActivity. Foram duas contas (pessoal e trabalho), com 171 imagens de attachments copiadas manualmente.

**NotebookLM** — O mais complexo. Primeiro, um inventário manual de todos os notebooks (149 no total, em 3 contas) foi criado como tabela markdown. Depois, um script Playwright baixou os dados de cada notebook: chats, audio briefs, notas geradas, e metadados (guide summaries e sources). Dois notebooks ficaram inacessíveis por serem compartilhados com acesso revogado.

### O que não foi possível coletar

**Copilot/Bing Chat** — Dados permanentemente perdidos. A Microsoft apaga o histórico após 90 dias de inatividade na conta.

**Cursor IDE** — Fonte fantasma. As sessões foram perdidas, com apenas um transcript sobrevivente.

## Etapa 2: Padronização (parsers)

Cada plataforma tem seu próprio parser — um tradutor que lê o formato proprietário e converte pra um formato comum. Todos os parsers produzem as mesmas tabelas com as mesmas colunas:

### Conversa

Cada conversa registra: identificador único, plataforma de origem, título, quando foi criada e atualizada, quantas mensagens tem, qual modelo foi usado, a conta de origem, o modo de uso (chat, busca, pesquisa), o projeto associado, e a URL original.

### Mensagem

Cada mensagem registra: identificador único, a qual conversa pertence, plataforma, posição na sequência, quem escreveu (usuário, assistente ou sistema), o conteúdo textual, o modelo que respondeu, quando foi criada, contagem de palavras, nomes de arquivos anexados, tipos de conteúdo, e campos opcionais pra raciocínio (thinking) e resultados de ferramentas.

### Particularidades por plataforma

Cada parser lida com as idiossincrasias da sua fonte:

- **ChatGPT** resolve mensagens de ferramenta (tool messages) colando o resultado na mensagem do assistente que vem em seguida. Também detecta modo "research" quando o modelo faz buscas. As imagens DALL-E que perderam a conversa original são preservadas como conversas sintéticas.

- **Claude.ai** junta blocos de conteúdo (texto, código, imagens) em uma única string, preserva nomes de arquivos e attachments, e faz merge de dois exports com deduplicação — conversas que existem nos dois são atualizadas com os metadados mais recentes.

- **DeepSeek** reconstrói a conversa a partir de uma árvore de nós, separa fragmentos por tipo (request, response, thinking, search), e normaliza timezones pra UTC.

- **Qwen** também navega uma árvore de mensagens, extraindo timestamps de dentro de listas de conteúdo aninhadas. Detecta e avisa quando encontra múltiplas raízes numa mesma conversa (dado malformado).

- **Perplexity** herda o timestamp do thread pra todas as mensagens (limitação do export — não existe timestamp por mensagem).

- **Gemini** prefixa IDs com o nome da conta pra evitar colisões entre contas. Lida com conversas sem nenhum timestamp, propagando o valor ausente e logando um aviso.

- **NotebookLM** combina duas fontes: inventário markdown pra metadados + downloads Playwright pra conteúdo. Audio briefs são prepended como mensagem de sistema. Guides e sources são tabelas auxiliares com resumos gerados e nomes dos documentos uploadados. Dados órfãos (downloads sem entrada no inventário) são ignorados.

### Enriquecimento na padronização

Durante a gravação, cada mensagem recebe automaticamente uma contagem de palavras calculada a partir do conteúdo textual. Projetos são extraídos quando disponíveis: 48 nativos do ChatGPT (1.042 conversas linkadas) e 82 do Claude.ai (385 conversas linkadas).

## Etapa 3: Unificação (merge)

Após todos os parsers rodarem, seus resultados são combinados em tabelas unificadas. Cada tipo de dado (conversas, mensagens, projetos, guides, sources) é concatenado de todas as fontes.

Nessa etapa, duplicatas são removidas — se o mesmo identificador de conversa ou mensagem aparecer mais de uma vez (por exemplo, ao rodar o pipeline duas vezes), apenas a primeira ocorrência é mantida.

O resultado final são arquivos Parquet no diretório unificado, prontos pra consulta.

### Ingestão incremental (CLI)

Pra uso diário, existe um atalho write-once: `scripts/ingest_cli.py`. Ele roda só pros 3 parsers CLI e em vez de reconstruir o unified do zero, faz UPSERT por `conversation_id`:

1. Copy incremental (idêntico ao `copy_cli_data.py`, mas retorna lista dos arquivos afetados)
2. Parsers CLI processam **apenas** os arquivos novos/atualizados (método `parse_files()`)
3. UPSERT em `data/unified/`: adiciona conversas novas, substitui as retomadas, preserva todas as outras
4. Regenera `data/curated/pending_categorization.csv` (fila de conversas CLI sem `project_group`)
5. Imprime quadro resumo no terminal

**Garantia write-once:** deletar um arquivo de `data/raw/` **não** remove a conversa correspondente de `data/unified/`. Escrita atômica (`.tmp` + rename) garante que falha no meio deixa o parquet anterior íntegro.

## Consulta

A camada de consulta usa DuckDB — um banco de dados analítico que roda direto sobre os arquivos Parquet sem precisar de servidor. Cada arquivo é registrado como uma tabela virtual, permitindo consultas SQL sobre todo o dataset.

A partir daí, notebooks Quarto (.qmd) fazem as análises exploratórias: streamgraphs de atividade, padrões temporais, comparative prompting, arqueologia temática.

## Fontes CLI (ferramentas de desenvolvimento)

Alem das plataformas web, o pipeline tambem processa dados de 3 ferramentas de desenvolvimento usadas no terminal. Diferente das plataformas de chat, essas fontes produzem sessoes de trabalho com uso intensivo de ferramentas (leitura de arquivos, execucao de comandos, edicao de codigo).

**Claude Code** - Sessoes do Claude Code CLI armazenadas em `~/.claude/projects/`. Formato JSONL com mensagens, thinking blocks (raciocinio interno do modelo), e tool calls detalhados. Alem das sessoes principais (interacao humano-AI), o Claude Code cria subagents - agentes delegados que executam tarefas especificas. Esses subagents sao conversas AI-AI, marcadas separadamente na base.

**Codex** - Sessoes do Codex CLI (OpenAI) em `~/.codex/sessions/`. Formato JSONL com dois canais paralelos de eventos. O assistente pode raciocinar antes de responder, e os comandos executados incluem tempo de execucao e codigo de saida.

**Gemini CLI** - Sessoes do Gemini CLI (Google) em `~/.gemini/tmp/`. Formato JSON com thoughts (raciocinio), tokens detalhados, e tool calls inline. O formato mais limpo dos tres.

Como essas fontes sao "live" (os dados ficam no home directory e crescem a cada uso), o pipeline inclui um passo de copia incremental que cria um snapshot em `data/raw/` antes de processar. A copia nunca apaga dados do snapshot - se o usuario arquivar sessoes antigas do home, elas permanecem na base de pesquisa.

## Enrichment (pos-merge, opcional)

Apos o pipeline principal, enrichments derivados podem ser aplicados sobre os dados unificados:

```bash
python scripts/run_enrichment.py              # offset default
python scripts/run_enrichment.py --offset 3   # offset customizado
```

Enrichments disponiveis:
- **episode_id** — detecta "comparative prompting" (mesmo prompt enviado a multiplas plataformas). Gera `episodes.parquet`, `episode_messages.parquet` e adiciona coluna `episode_id` em `messages.parquet`.

Enrichments sao algoritmicos (recalculaveis) e idempotentes. Devem rodar DEPOIS do pipeline principal.

## Numeros finais

### Plataformas web (interacao humano-AI)

| Plataforma | Conversas | Mensagens | Periodo |
|---|---|---|---|
| Claude.ai | 996 | 25.035 | nov/2024 - mar/2026 |
| ChatGPT | 1.167 | 16.918 | dez/2022 - mar/2026 |
| Qwen | 108 | 1.426 | fev/2025 - mar/2026 |
| DeepSeek | 78 | 516 | jan/2025 - mar/2026 |
| Perplexity | 78 | 340 | ago/2024 - mar/2026 |
| Gemini | 80 | 674 | out/2024 - mar/2026 |
| NotebookLM | 149 | 114 | jun/2024 - mar/2026 |

### Ferramentas CLI (interacao humano-AI + AI-AI)

| Ferramenta | Sessoes humano-AI | Sessoes AI-AI (subagents) | Mensagens | Tool Events | Periodo |
|---|---|---|---|---|---|
| Claude Code | 404 | 1.767 | 122.153 | 80.796 | fev/2026 - mar/2026 |
| Codex | 104 | - | 2.407 | 5.889 | fev/2026 - mar/2026 |
| Gemini CLI | 11 | - | 182 | 86 | mar/2026 |

### Manual saves (conversas resgatadas do filesystem)

Alem das plataformas web e CLIs, 3 parsers dedicados processam conversas salvas manualmente no filesystem (clippings Obsidian, copypaste de chats web, terminal Claude Code). Detalhes em `docs/research/inventario-txt-filesystem.md`.

### Totais

| Metrica | Quantidade |
|---|---|
| Conversas (humano-AI) | 3.202 |
| Conversas (AI-AI / subagents) | 1.767 |
| Total conversas | 4.969 |
| Total mensagens | 161.307 |
| Total tool events | 80.627 |
| Fontes | 13 (10 originais + 3 manual saves) |

Alem das conversas: 82 projetos Claude.ai, 48 projetos ChatGPT, 144 guides NotebookLM, 1.306 sources NotebookLM, 171 imagens Gemini, e 1.133 arquivos do export OpenAI.

## Como ficou a base

O resultado do pipeline é um conjunto de 5 tabelas interligadas, todas consultáveis via SQL.

### Mapa das tabelas

```
┌──────────────────────┐      ┌───────────────────────────┐
│    conversations     │      │         messages          │
│──────────────────────│      │───────────────────────────│
│ conversation_id (PK) │◄──┐  │ message_id (PK)           │
│ source               │   │  │ conversation_id (FK) ────►│
│ title                │   │  │ source                    │
│ created_at           │   │  │ sequence                  │
│ updated_at           │   │  │ role                      │
│ message_count        │   │  │ content                   │
│ model                │   │  │ model                     │
│ account              │   │  │ created_at                │
│ mode                 │   │  │ word_count                │
│ project              │   │  │ attachment_names          │
│ url                  │   │  │ content_types             │
└──────────┬───────────┘   │  │ thinking                  │
           │               │  │ tool_results              │
           │               │  └───────────────────────────┘
           │               │
           ▼               │
┌─────────────────────┐    │ ┌───────────────────────────┐
│conversation_projects│    │ │        guides             │
│─────────────────────│    │ │───────────────────────────│
│ conversation_id (FK)│────┘ │ conversation_id (FK) ────►│
│ project_tag         │      │ guide_summary             │
│ tagged_by           │      │ source_count              │
│ confidence          │      │ source_names              │
└─────────────────────┘      └───────────────────────────┘
                                          │
                             ┌───────────────────────────┐
                             │        sources            │
                             │───────────────────────────│
                             │ conversation_id (FK) ────►│
                             │ source_uuid               │
                             │ source_name               │
                             └───────────────────────────┘
```

As três primeiras tabelas (conversations, messages, conversation_projects) existem pra todas as fontes. As duas últimas (guides, sources) são exclusivas do NotebookLM.

### Exemplo: como uma conversa aparece na base

**Na tabela conversations:**

| source | title | created_at | message_count | model | mode |
|---|---|---|---|---|---|
| chatgpt | Data venia explicada | 2026-03-17 20:13 | 2 | gpt-5-3 | chat |
| claude_ai | YAML structure for Python project | 2025-11-15 10:42 | 800 | — | chat |
| deepseek | — | 2025-03-12 09:30 | 12 | deepseek-chat | search |

**Na tabela messages (da mesma conversa):**

| role | content (trecho) | word_count | model | content_types |
|---|---|---|---|---|
| user | Bom, vamos esquecer isso. Vamos trabalhar com todos os passo... | 84 | — | text |
| assistant | Claro! Vamos interpretar o dendrograma do agrupamento hier... | 409 | gpt-4o | text |
| user | Make this text 75% longer. | 5 | — | text |

**Na tabela conversation_projects:**

| project_tag | tagged_by |
|---|---|
| Sicredi - Redesign do Canais Digitais | chatgpt_native |
| Total Survey Quality Assessment (TSQA) V1 | claude_ai_native |

### Consultando com SQL

A base pode ser consultada diretamente com SQL via DuckDB. Alguns exemplos do que se consegue extrair:

**Mensagens por plataforma e média de palavras:**

| Plataforma | Mensagens | Média de palavras/msg |
|---|---|---|
| Claude.ai | 25.035 | 247 |
| ChatGPT | 16.918 | 261 |
| Qwen | 1.426 | 360 |
| Gemini | 674 | 213 |
| DeepSeek | 516 | 413 |
| Perplexity | 340 | 255 |
| NotebookLM | 114 | 438 |

**As 5 conversas mais longas do dataset:**

| Plataforma | Título | Msgs | Total palavras |
|---|---|---|---|
| Claude.ai | YAML structure for Python project configuration | 800 | 212.714 |
| ChatGPT | chat principal | 797 | 214.151 |
| Claude.ai | Revisão de documentação do projeto | 575 | 69.621 |
| Claude.ai | Análise exploratória de variáveis do feature engineering | 448 | 125.287 |
| Claude.ai | CodeMarker v2 development status | 375 | 61.429 |

**Projetos com mais conversas associadas:**

| Projeto | Origem | Conversas |
|---|---|---|
| Studies | ChatGPT | 154 |
| MOSx | ChatGPT | 124 |
| Dasa | ChatGPT | 88 |
| InDrive - Etnografia | ChatGPT | 64 |
| Statistics | ChatGPT | 55 |

**Volume mensal (últimos 6 meses):**

| Mês | Conversas ativas | Mensagens |
|---|---|---|
| 2025-10 | 143 | 1.955 |
| 2025-11 | 183 | 5.769 |
| 2025-12 | 107 | 3.892 |
| 2026-01 | 99 | 1.742 |
| 2026-02 | 131 | 3.078 |
| 2026-03 | 106 | 1.222 |

Qualquer pergunta que possa ser expressa em SQL sobre conversas, mensagens, projetos, fontes ou temporalidade pode ser respondida diretamente sobre essa base.

## Limitacoes conhecidas

- **Perplexity**: sem timestamps individuais por mensagem — todas herdam o timestamp do thread
- **Gemini**: 5 conversas sem nenhum timestamp (MyActivity nao cobriu 100%)
- **Claude.ai/Gemini/NotebookLM**: modelo usado por mensagem nem sempre disponivel no export
- **Copilot e Cursor**: dados permanentemente perdidos
- **NotebookLM**: conteudo original dos sources (PDFs, URLs) nao veio no export — so os nomes
- **Codex**: tokens absolutos nao disponiveis (so rate limits percentuais)
- **Claude Code subagents**: thinking blocks sao signed/encrypted pela Anthropic, conteudo extraido mas signature ignorada
- **Contagem de palavras**: calculada por split simples, nao por tokenizacao — suficiente pra analise comparativa mas nao precisa pra estimativas de custo
