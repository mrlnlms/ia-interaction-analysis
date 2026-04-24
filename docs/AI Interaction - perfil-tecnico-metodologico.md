# Perfil Técnico-Metodológico do Projeto

**AI Interaction Analysis** — Estudo longitudinal N=1 de interação humano-AI  
Período: dez/2022 – mar/2026 (~3,3 anos) | 13 fontes | ~192k mensagens  
Autor: Marlon Lemes  
Estado: 15/abr/2026

---

## 1. Engenharia de Dados

### 1.1 Pipeline ETL completo

O pipeline segue três etapas: **Coleta → Padronização → Unificação**.

```
Raw (JSON/JSONL/MD/TXT)
  → 13 Parsers (src/parsers/)     → Parquet por fonte (data/processed/)
  → Merge com dedup (src/merge.py) → Parquet unificado (data/unified/)
  → Enrichment algorítmico         → episode_id, campos derivados
  → DuckDB (src/db.py)             → Consultas SQL sobre Parquet
  → Quarto notebooks                → Análises
```

Cada fonte tem um parser dedicado que herda de `BaseParser` (`src/parsers/base.py`), implementando o método `parse()` e gerando três DataFrames padronizados: conversations, messages, events.

### 1.2 Parsers — 13 implementações para 10 fontes + 3 formatos manuais

| # | Parser | Tipo | Formato de entrada | Desafios técnicos |
|---|---|---|---|---|
| 1 | `claude_ai.py` | web-chat | JSON (export oficial) | 82 projetos com system prompts, docs e metadados extraídos |
| 2 | `chatgpt.py` | web-chat | JSON (extensão Chrome) | 48 projetos nativos, DALL-E linkado, tabelas auxiliares (files, financeiro) |
| 3 | `qwen.py` | web-chat | JSON | Reasoning content nativo preservado |
| 4 | `deepseek.py` | web-chat | JSON | Attachments em 44 msgs não extraídos (lacuna documentada) |
| 5 | `perplexity.py` | web-chat | JSON | Modo search vs chat |
| 6 | `gemini.py` | web-chat | JSON (scraper Playwright) | 2 contas, 171 imagens, cruzamento com Google MyActivity |
| 7 | `notebooklm.py` | web-rag | JSON (script Playwright) | 3 contas, 144 guides, 1.306 sources, 17 chats + 8 briefs como system |
| 8 | `claude_code.py` | CLI | JSONL | Subagents com interaction_type (human_ai/ai_ai), parent_session_id, 352 sessões órfãs reconstruídas via session-meta |
| 9 | `codex.py` | CLI | JSONL | Rate limits % (sem tokens absolutos) |
| 10 | `gemini_cli.py` | CLI | JSONL | — |
| 11 | `clippings_obsidian.py` | manual | Markdown + YAML frontmatter | 20 ChatGPT no gap jul-set/2025 + 1 Claude.ai |
| 12 | `copypaste_web.py` | manual | TXT bruto | Heurística de separação de turnos, sem timestamps por msg |
| 13 | `terminal_claude_code.py` | manual | TXT (terminal renderizado) | Sessões pré-pipeline cujo JSONL original foi perdido |

### 1.3 Schema unificado

Quatro dataclasses com validação em `__post_init__` (`src/schema/models.py`):

- **Conversation**: conversation_id, source, title, created_at, updated_at, message_count, model, account, mode, project, url, interaction_type, parent_session_id
- **Message**: message_id, conversation_id, source, sequence, role, content, model, created_at, account, token_count, word_count, attachment_names, content_types, thinking, tool_results
- **ToolEvent**: event_id, conversation_id, message_id, source, event_type, tool_name, file_path, command, duration_ms, success, metadata_json
- **ConversationProject**: conversation_id, project_tag, tagged_by, confidence

Enumerações controladas: 10 sources válidos, 3 roles, 7 modes, 2 interaction_types.

### 1.4 Normalização de timestamps

Todos os parsers normalizam timestamps para **BRT naive** (`America/Sao_Paulo`) via `BaseParser._ts()`. O método aceita: None/NaN → NaT, epoch em segundos (UTC), ISO com timezone (respeita offset), ISO sem timezone (assume UTC). Patch específico para Gemini account-1 que exportava +03:00 em vez de -03:00.

### 1.5 Merge com deduplicação

`src/merge.py` implementa merge acumulativo sobre 7 tabelas com chaves de dedup compostas:

| Tabela | Chave de dedup |
|---|---|
| conversations | conversation_id |
| messages | message_id |
| events | event_id |
| conversation_projects | [conversation_id, project_tag, tagged_by] |
| project_metadata | name |
| guides | conversation_id |
| sources | [conversation_id, source_uuid] |

### 1.6 Camada de consulta (DuckDB)

`DuckDBManager` (`src/db.py`) cria conexão in-memory e registra cada Parquet do diretório unificado como view SQL. Implementa context manager. Queries retornam DataFrames pandas.

### 1.7 Cópia incremental de dados CLI

`scripts/copy_cli_data.py` copia incrementalmente dados live de `~/.claude`, `~/.codex`, `~/.gemini` para `data/raw/`. Preserva snapshot mesmo se dados originais forem deletados.

### 1.8 Testes automatizados

- **139 testes coletados** (16 arquivos) cobrindo todos os parsers, DuckDB, merge e features.
- Dois code reviews completos realizados durante o desenvolvimento.

### 1.9 Bugs identificados e corrigidos no processo

| Bug | Impacto | Fix |
|---|---|---|
| Claude Code parser descartava user messages quando content era string direta | 238 sessões afetadas, 10.7k msgs perdidas | 3 linhas em claude_code.py |
| Merge acumulativo não deduplicava 4 tabelas | Inflação 4× após 4 pipeline runs | Chaves compostas para todas as 7 tabelas |
| 352 sessões CC órfãs (JSONL raiz perdido upstream) | Sessões invisíveis no dataset | Reconstrução via session-meta (stub parent) |
| Timestamps Gemini acc-1 com offset invertido | Horários 6h defasados | Patch específico no parser |
| 37 conversas caindo em "Empty" silenciosamente | Categorização incompleta | Cell de validação automática no notebook |

---

## 2. Ciência de Dados

### 2.1 Dataset consolidado

| Métrica | Valor |
|---|---|
| Fontes | 13 (7 web + 3 CLI + 3 manual) |
| Conversas human_ai | 3.202 |
| Conversas ai_ai (subagents) | 1.767 |
| Total conversas | 4.969 |
| Total mensagens | ~192.000 |
| Tool events | 80.627 |
| Projetos nativos linkados | 130 (82 Claude.ai + 48 ChatGPT) |
| Período | dez/2022 – mar/2026 |

### 2.2 Profiling descritivo

18 notebooks de data-profile com template padronizado de 15 seções (`notebooks/data-profile/`):
- 1 consolidado geral + 3 consolidados por tipo (web-chat, web-rag, CLI) + 9 por ferramenta + 5 por subconta
- Módulo compartilhado `src/notebook_config.py` (cores, labels, tipos)
- Métricas: distribuição temporal, comprimento de mensagens, modelos usados, tool usage, thinking, subagents

### 2.3 Análise exploratória (EDA)

3 notebooks em `notebooks/eda/`:
- **Streamgraph** de atividade por fonte (10 fontes, human_ai vs ai_ai)
- **EDA cross-plataforma**: temporal, comparative prompting
- **10 padrões analíticos** identificados

### 2.4 Enrichment algorítmico

**episode_id** — detecção de "comparative prompting" (mesmo prompt enviado a múltiplas plataformas):
- Método: similaridade de texto via rapidfuzz (threshold ≥70%, mensagens user >20 chars, mesmo dia)
- Resultado: **863 pares** detectados
- Pares mais frequentes: ChatGPT × Claude.ai (184), ChatGPT × Qwen (111), DeepSeek × ChatGPT (102)
- Achado: sem restrição de janela temporal, 2.503 pares — dois fenômenos distintos: (1) comparative prompting real (<24h, score 93-98%) e (2) repetição temática (>7 dias, score 73-77%)

### 2.5 Enrichment curado (decisão humana)

Quatro parquets em `data/curated/`, produzidos manualmente e NUNCA sobrescritos pelo pipeline:

| Parquet | Registros | Descrição |
|---|---|---|
| `enriched_projects.parquet` | 2.011 convs, 39 groups | Rodada 1 — project_group cross-plataforma |
| `topics_vocabulary.parquet` | 152 topics, 16 topic_types | Vocabulário unificado controlado |
| `conversation_topics.parquet` | 3.535 registros | Topics primary + secondary por conversa |
| `entity_hierarchy.parquet` | 3.292 rows, 3.067 convs | Hierarquia 4 níveis: 16 entities, 123 subs, 187 sub_subs |

### 2.6 Categorização completa — 3.268/3.268 conversas human_ai (100%)

Processo em 3 rodadas:

1. **Rodada 1 — project_groups** (nb 04-05): 34 groups cross-plataforma a partir de 5 fontes. 166 mapeamentos individuais. Cobertura: 60,8%.
2. **Rodada 2 — topics + secondaries** (nb 05-v2): dissecação semântica dos groups. 154 topics no vocabulário unificado. 26 merges de duplicatas, 28 secondaries promovidos. 5 sessões de trabalho (02-05/abr/2026).
3. **Rodada 3 — entity hierarchy + órfãs** (nb 13-15): modelo de granularidade assimétrica aplicado em ~3.000 convs. 938 órfãs classificadas. Hierarquia final de 4 níveis com 8 mecanismos de override.

### 2.7 Visualizações

- **Sankey diagrams** (Plotly): instrumento epistêmico central — cruzamentos visuais revelam miscategorizações que listas não mostram. Múltiplas versões: 2-col (PG→entity), 4-col (PG→sub_sub→sub→entity), 5-col (com source)
- **Streamgraphs**: evolução temporal por fonte
- **Dot plots**: timeline de entidades
- **Grafos** (NetworkX): genealogia conceitual

### 2.8 Análises interpretativas (pós-categorização)

5 notebooks executores em `notebooks/analysis/main-04/`, aplicando o framework Cattell × técnicas × espelho/janela:

| Notebook | Modo Cattell | Pergunta |
|---|---|---|
| P-mode | P | Como topics evoluem ao longo de ~3,3 anos (1 pessoa)? |
| Q-mode | Q | Quais plataformas se parecem (perfil de topics)? |
| R-mode | R | Quais topics andam juntos? |
| Sequential | O/T | Como plataformas mudam ao longo do tempo? |
| Platform Signatures | S | Topics exclusivos vs compartilhados num snapshot? |

**Achado metodológico central**: coocorrência (R-mode) não captura genealogia — topics são quase-exclusivos por chat. A genealogia aparece no Sequential R-mode (análise temporal de sequências).

---

## 3. Metodologia

### 3.1 Design do estudo

- **Tipo**: estudo longitudinal + transversal (mixed-design), N=1, naturalístico
- **Dados**: pré-existentes de uso real espontâneo (não experimentais)
- **Período**: ~3,3 anos (dez/2022 – mar/2026)
- **Fontes**: 13 plataformas, 10 originais + 3 formatos de resgate manual
- **Lacuna na literatura**: estudos longitudinais de HAI encontrados são experimentais, curtos (3-4 semanas), mono-plataforma. Este é naturalístico, ~3,3 anos, 13 fontes.

### 3.2 Fundamentação teórica

Três corpos teóricos convergentes:

**Conversation Analysis (CA):**
- Sacks, Schegloff & Jefferson (1974) — turn-taking (20.000+ citações)
- Schegloff & Sacks (1973) — adjacency pairs
- Schegloff, Jefferson & Sacks (1977) — repair

**Human-AI Interaction (HAI):**
- Morris (Google DeepMind, 34.000+ citações)
- Liao (U. Michigan, 14.800+ citações)
- Amershi — Guidelines CHI 2019

**Autoetnografia aplicada a AI:**
- Wang (2025), Panke (2025)
- Cunningham & Jones (2005)
- Kaltenhauser, Stefanidi & Schoning (CHI 2024, survey de 31 papers)

### 3.3 Quatro camadas autoetnográficas sobrepostas

| Camada | Referência | Operação neste projeto |
|---|---|---|
| Autoetnografia clássica | Cunningham & Jones, 2005 | Trajetória pessoal como dado |
| Autobiographical Design | Neustaedter & Sengers, 2012 | Pesquisador como designer-usuário (plugin Qualia Coding usado em projetos reais) |
| Autotechnography | Gaver, 2022 | IAs co-produzindo decisões intelectuais, indistinguíveis das do pesquisador |
| Meta-autoetnografia | — | IA reconstruindo como IA foi usada, via o próprio corpus |

### 3.4 Mixed Analysis como framework epistêmico

Quatro teóricos da costura conceitual:

- **Heinz von Foerster** (cibernética de 2ª ordem) — observação de 2ª ordem; R-analysis = espelho, Q-analysis = janela
- **Bruno Latour** (1986) — inscrições em cascata; quantitizar = subir a cadeia; qualitizar = descer
- **Karin Knorr-Cetina** (2001) — objetos epistêmicos: nunca fecham, geram perguntas
- **Normand Péladeau** (2021, Routledge) — primeira aparição formal de R-mode/Q-mode na literatura de mixed methods

**Contribuição original — distância espelho/janela:** quando R-analysis é aplicada sobre códigos qualitativos, o output pode ser espelho (revela o codificador) ou janela (revela o fenômeno). Em autoetnografia, espelho é feature, não ruído.

### 3.5 Perguntas-guia duais

- **Pergunta A (fenômeno):** Como a interação humano-AI multi-plataforma ao longo de ~3,3 anos co-produziu uma trajetória intelectual N=1?
- **Pergunta B (método):** Como a sobreposição de 4 camadas autoetnográficas opera num projeto com dataset cross-plataforma?

### 3.6 Cinco camadas de natureza distinta no pipeline

| Camada | Reprodutibilidade |
|---|---|
| Parsing e merge | Mecânica (determinística) |
| Profiling | Reprodutível com os mesmos insumos |
| Imputation | Reprodutível com os mesmos insumos |
| Enrichment | Não reprodutível — julgamento humano |
| Categorização/taxonomia | Não reprodutível — decisão qualitativa |

Esta distinção é declarada explicitamente: as duas últimas camadas são êmicas (derivadas do vocabulário do pesquisador) e não necessitam inter-rater agreement — são espelho consciente.

### 3.7 Modelo de granularidade assimétrica

Alternativa ao modelo hierárquico simétrico (Area → Domain → Code) que travou por impor a mesma forma sobre objetos incompatíveis:

**Três modos por project_group:**
- `atômico` — o group é a entidade (ex: Caju, Indrive Try)
- `atômico+fases` — entidade com estrutura interna (ex: Sicredi, Dasa)
- `balde` — container onde entidades reais são os topics internos (ex: Studies, Portfolio)

**8 mecanismos de override** desenvolvidos empiricamente: entity_rename, forced_sub, topic_promote, topic_promote_subsub, entity_parent, forced_chain, conv_pg_override, conv_topic_override.

**Inversão pragmática**: ao longo da dissecação, ficou claro que `sub_sub` é o rótulo de referência funcional (o nome pelo qual o pesquisador reconhece o chat), enquanto `entity` virou container/scaffolding. A hierarquia nominal está invertida em relação à hierarquia lida.

### 3.8 O Sankey como instrumento epistêmico

O Sankey não é apenas visualização — é o gatilho da investigação. Linhas indo para containers inesperados revelam miscategorizações que listas não mostram. O ritmo "investigar → mostrar dados → decidir → aplicar → renderizar → visualizar Sankey → próximo caso" é inegociável. Tentativas de batch sem renderização intermediária pioraram os resultados sistematicamente.

### 3.9 Série canônica como dado

5 storylines em `notebooks/main/`, validados frase a frase em 1ª pessoa:

| Storyline | Conteúdo | Operação recursiva |
|---|---|---|
| 00-genese | Nascimento do projeto | Reconstruiu a gênese usando o dataset que o projeto criou |
| 01-padronizacao | Pipeline de padronização | Reconstruiu o pipeline usando dados padronizados por ele |
| 02-categorizacao | Taxonomia e enrichment | Categorizou conversas que contêm a discussão sobre como categorizar |
| 03-metodologia | Enquadramento metodológico | Consolidou o método usando canônicos e docs produzidos dentro do escopo |
| 04-analise | Framework analítico aplicado | Aplicou o framework produzido pelo corpus ao próprio corpus |

Os storylines não são paratexto — são simultaneamente documentação do método e instância do método. São evidência empírica da sobreposição de 4 camadas autoetnográficas, dado empírico da viabilidade do método, e casos concretos de espelho deliberado.

### 3.10 Achados metodológicos transversais

- **Títulos auto-gerados mentem sistematicamente** — "Plotly Positron" era TQSA funil email, "Importar CSV Positron" era Cobranded, "Churn Storytelling" era Qualia Ecosystem. Categorização por título é armadilha.
- **Dois fenômenos no episode_id** — comparative prompting real (<24h) vs repetição temática (>7 dias). A ausência de janela temporal revela padrões de recorrência.
- **Subagents como fenômeno** — 98,7% das sessões Claude Code usam delegação AI-AI. 1.767 sessões AI-AI. Padrão: humano decide, AI orquestra, subagents executam.
- **Export friction como dado etnográfico** — fricção extrema para exportar dados de plataformas (especialmente OpenAI), 87% dos dados invisíveis sem workaround.
- **Método invariante** — "desestruturado → pipeline → padrões → nomeação" — mesmo gesto em todos os projetos do pesquisador (Archaeologist, Qualia, este).
- **Mise en abyme** — o corpus que produziu o framework sendo analisado pelo framework — pesquisa sobre pesquisa sobre pesquisa.

---

## 4. Referências bibliográficas citadas na fundamentação

- Amershi, S. et al. (2019). Guidelines for Human-AI Interaction. CHI.
- Bakeman, R. & Gottman, J. M. (1997). Observing Interaction.
- Benzécri, J.-P. (1960s). Analyse des Correspondances.
- Cattell, R. B. (1952). Factor Analysis.
- Cunningham, S. J. & Jones, M. (2005). Autoethnography and Digital Libraries.
- Gaver, W. (2022). Autotechnography.
- Kaltenhauser, A., Stefanidi, E. & Schoning, J. (2024). "You, Me, and the Machine" — Autoethnography in HCI. CHI 2024 (survey de 31 papers).
- Kass, G. V. (1980). CHAID.
- Knorr-Cetina, K. (2001). Objectual Practice — epistemic objects.
- Latour, B. (1986). Visualization and Cognition — inscriptions.
- Li, I., Dey, A. & Forlizzi, J. (2010). Personal Informatics Model.
- Liao, Q. V. et al. — Human-AI Interaction.
- Morris, M. R. — Google DeepMind, Human-AI Interaction.
- Neustaedter, C. & Sengers, P. (2012). Autobiographical Design in HCI.
- Panke, S. (2025). AI and autoethnography.
- Péladeau, N. (2021). R-mode/Q-mode in mixed methods. Routledge.
- Sacks, H., Schegloff, E. A. & Jefferson, G. (1974). Turn-taking in conversation.
- Schegloff, E. A. & Sacks, H. (1973). Opening up closings — adjacency pairs.
- Schegloff, E. A., Jefferson, G. & Sacks, H. (1977). Preference for self-correction.
- Shepard, R. N. (1962). MDS.
- Sokal, R. R. & Sneath, P. H. A. (1963). Principles of Numerical Taxonomy.
- Torgerson, W. S. (1952). Multidimensional Scaling.
- von Foerster, H. — Second-order cybernetics.
- Wang, D. (2025). AI and autoethnography.

---

## 5. Estrutura do repositório

```
src/
  schema/models.py          — 4 dataclasses do schema unificado
  parsers/base.py           — classe abstrata BaseParser
  parsers/<fonte>.py        — 13 parsers (1 por fonte/formato)
  db.py                     — DuckDBManager (views SQL sobre Parquet)
  merge.py                  — merge acumulativo com dedup
  notebook_config.py        — módulo compartilhado dos notebooks

scripts/
  run_pipeline.py           — orquestra 13 parsers + merge
  copy_cli_data.py          — cópia incremental de dados CLI live

data/
  raw/                      — exports originais (gitignored)
  processed/                — parquets por fonte
  unified/                  — parquets consolidados
  curated/                  — anotações humanas (NUNCA sobrescrito)

notebooks/
  main/                     — 5 storylines canônicos (série narrativa)
  data-profile/             — 18 notebooks de profiling descritivo
  enrichment/               — 15+ notebooks de categorização e enrichment
  analysis/main-04/         — 5 notebooks executores (framework analítico)
  eda/                      — 3 notebooks de análise exploratória
  qualitizing/              — notebooks de análise qualitativa/interpretativa

docs/
  backlog.md                — estado do projeto, pendências, lacunas
  pipeline-overview.md      — documentação do pipeline
  research/                 — fundamentação teórica, metodologia, inventários

tests/                      — 139+ testes (16 arquivos)
```

---

*Documento gerado em 15/abr/2026 para alimentar NotebookLM e cruzar com requisitos de TCC.*
