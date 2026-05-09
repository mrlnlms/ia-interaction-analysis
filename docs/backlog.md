# Backlog do Projeto

Estado em 2026-05-09 (pos-DVC update do filho 2026-05-07: agent_memories nova, +2 meses de dados). Este projeto eh consumer + analise. Captura, parse e merge canonicos vivem em `~/Desktop/multi-ai-session-data-extractor/`. Serie canonica 00-04 completa em `notebooks/main/` + 00-home como indice (#21 fechado 2026-05-09).

> **Items migrados pro filho** (captura/parse/integração pipeline) foram extraídos pra
> `~/Desktop/multi-ai-session-data-extractor/docs/research/migration-from-analysis-2026-05-04/2026-05-04-backlog-items-pendentes.md`.
> 18 items, vários provavelmente já fechados — verificar status no filho.

---

## Mapa de ataque — pendente neste projeto

Indice priorizado de tudo que esta aberto **aqui** (analise, curated, notebooks). Itens removidos do mapa estao no doc do filho ou em "Concluido" abaixo.

| # | Status | Area | Item aberto | Esforco | Impacto | Dependencia |
|---|---|---|---|---|---|---|
| 1 | [x] | **Infra/Backup** | DVC + Google Drive configurado, **2 remotes separados desde 2026-05-04** (`ai-interaction-source-dvc` filho / `ai-interaction-analysis-dvc` pai). `curated` versionado aqui, `processed`/`unified` import do filho. Runbook: `docs/dvc-runbook.md` | — | — | — |
| 4 | [ ] | **Categorizacao (Etapa 5)** | Refatorar sub_sub como topic primario (inversao pragmatica) | Medio | Alto — bloqueia rodada 3 | — |
| 5 | [ ] | **Categorizacao (Etapa 5)** | Revisar bulk do dia 4 do nb 15 (4/abr 12h14) | Medio | Alto — possiveis erros contaminam 04 | — |
| 6 | [ ] | **Categorizacao (Etapa 5)** | Consolidar sub_subs genericos produzidos sob fadiga (dias 4-5) | Medio | Medio | #4 (pode fazer junto) |
| 7 | [ ] | **Categorizacao (Etapa 5)** | Auditoria de consistencia expandida (alem de topic_promote) | Baixo | Medio — preventivo | — |
| 9 | [ ] | **Analise** | `notebooks/analysis/main-04/00-base-plataforma-projeto.qmd` — Sankey baseline sem inferencia | Baixo | Alto — chao inquestionavel | — |
| 10 | [ ] | **Analise** | Re-rodar P-mode e R-mode do 04 apos finalizacao da categorizacao | Baixo | Alto | #4, #5, #6 |
| 17 | [~] | **Infra (boundary)** | ~~Passo de enrichment pos-merge no filho lendo `data/curated/` daqui~~ — **arquivado pos-split**: filho so faz parsing+merge mecanico, curated eh decisao humana e fica no pai. Se enrichment textual entrar no pipeline, roda aqui (pai), nao atravessa de volta | — | — | — |
| 19 | [x] | **Serie canonica** | ~~`notebooks/main/02-padronizacao` storyline~~ — feito. Ver `01-padronizacao-storyline.md` | — | — | — |
| 20 | [x] | **Serie canonica** | ~~`notebooks/main/03-categorizacao` storyline~~ — feito. Ver `02-categorizacao-storyline.md` | — | — | — |
| 21 | [x] | **Serie canonica** | ~~`notebooks/main/00-home` — indice narrativo~~ — feito 2026-05-09. Numeros vivos via DuckDB, por-onde-comecar por intencao, 5 storylines linkados, mermaid colorido por origem, tabela das views unified com agent_memories | — | — | — |
| 22 | [ ] | **Enrichment algoritmico** | Calibrar threshold episode_id + rodar `validate_episode_window.py` + integrar no pipeline (no filho) | Medio | Medio | — |
| 23 | [ ] | **Enrichment curado** | topic_id — continuacao de chat por fragmentacao de contexto (comparar pre/pos Claude Code 1M) | Alto | Medio | — |
| 24 | [ ] | **Enrichment curado** | Consolidar modelo V3 (reclassificar 152 topics como domains) — alternativa ao modelo atual | Alto | Baixo | #4 |
| 25 | [ ] | **EDA / Analise** | Subagents: padroes de delegacao AI-AI, modelos (opus/haiku/sonnet), nesting, trabalho delegado | Medio | Medio — lente de agentividade | — |
| 26 | [ ] | **EDA / Analise** | Comparative prompting expandido (incluir CLIs na deteccao) | Medio | Baixo | — |
| 27 | [ ] | **EDA / Analise** | Cruzamento temporal Archaeologist (2003-2022, 21 anos) + AI (2022-2026) + Qualia (612 commits) | Alto | Alto — achado historico | — |
| 50 | [ ] | **Categorizacao (Etapa 5)** | Categorizar 15 convs Grok (6) + Kimi (9) em `conversation_topics` + `entity_hierarchy` — sem isso elas ficam ausentes dos main-04 (Q-mode, R-mode, Platform Signatures). Workflow: rodar nb 05-project-enrichment-v2 + nb 15-estrategia-orfas sobre as novas convs | Baixo | Medio — destrava analises com 12 fontes reais | — |
| 49 | [x] | **Boundary extractor↔analysis** | Fronteira DVC formalizada 2026-05-04. **(a) namespaces**: 2 remotes Drive separados (`ai-interaction-source-dvc` filho / `ai-interaction-analysis-dvc` pai). **(b) reprodutibilidade**: mutable + rev_lock + git history. **(c) smoke test**: `scripts/smoke_test_unified.py` (schema + NOT NULL + VALID_SOURCES + nao-encolhimento). **Bonus**: `docs/unified-schema.md` como contrato anti-drift. Memory: `project_dvc_boundary_extractor_to_analysis` | — | — | — |

**Como atualizar:** ao concluir, marcar `[x]` E mover detalhe pra "Concluido". Ao descobrir item novo, adicionar com `#<proximo numero>`.

---

## Concluido

### Pipeline de dados (Fases 1 + 2 + 3, agora vivendo no filho)

- [x] 7 parsers web: ChatGPT, Claude.ai, DeepSeek, Qwen, Perplexity, Gemini, NotebookLM
- [x] 3 parsers CLI: Claude Code, Codex, Gemini CLI
- [x] 3 parsers manual saves: clippings_obsidian, copypaste_web, terminal_claude_code
- [x] Subagents Claude Code com `interaction_type` (human_ai/ai_ai) e `parent_session_id`
- [x] Schema: Conversation, Message, ToolEvent, ConversationProject
- [x] Merge com deduplicacao por conversation_id, message_id, event_id
- [x] DuckDB como camada de consulta sobre parquets (`src/db.py` — fica aqui)
- [x] Migracao 2026-04-27: extractors+parsers+reconcilers viraram projeto separado. `data/processed/` e `data/unified/` chegam por DVC import (frozen)

### Enriquecimento Fase 1

- [x] Projetos Claude.ai: 82 projetos, 385 conversas linkadas
- [x] Projetos ChatGPT: 48 projetos nativos, 1.042 conversas linkadas
- [x] ConversationProject unificado: 1.509 links cross-plataforma
- [x] NotebookLM: 144 guides + 1.306 sources
- [x] Tabelas auxiliares ChatGPT: DALL-E (17 geracoes) + Files (1.133 arquivos)
- [x] URLs em todas as conversas (2.649/2.651), word_count em todas as msgs

### EDA e qualitizing

- [x] Streamgraph 12 fontes (notebook 14)
- [x] EDA cross-plataforma: temporal, comparative prompting (863 pares) (08)
- [x] 10 padroes analiticos (09)
- [x] Arqueologia tematica: 14 temas, genealogia 24/mai-3/jun (10)
- [x] Grafo genealogico conceitual (11)

### Categorizacao curada (Etapas 1-4 do nb 15)

- [x] **project_group rodada 1**: 34 groups cross-plataforma, 166 mapeamentos, cobertura 60.8% (1.944 de 3.198 convs human_ai)
- [x] **project_group rodada 2**: 39 groups dissecados, 154 topics no vocabulario unificado, 26 merges, 28 secondaries promovidos
- [x] **Diagnostico taxonomia + modelo V3**: 16 topic_types e 13 group_types colapsavam 6 dimensoes em 1 coluna. V3 proposto (Area→Domain→Codes)
- [x] **Modelo de granularidade assimetrica**: cada `project_group` recebe modo (`atomico`, `atomico+fases`, `balde`). 8 mecanismos de override. Hierarquia 4 niveis. Notebook: `13-entidades-assimetricas.qmd`
- [x] **Categorizacao final cross-projeto** (nb 15, 7-9/abr): ~3000 convs com ~250 overrides curados. PINNED_TOP definidos. Bug `topic_promote` silencioso fixado (37+ convs em "Empty")
- [x] **Inventario completo 3268/3268 human_ai categorizadas** (2026-04-09): 938 orfas + 17 NotebookLM chats + 132 NotebookLM sem chat + 5 recuperadas do "lixo" (incluindo `c915b705` — berco do Qualia Coding mai/2025). GT Lixo com 182 convs inaproveitaveis
- [x] **Camada complementar single-PG** (nb 16): `entity_hierarchy_consolidated.parquet`, 1 row/conv, multi-membership colapsado. Pra contagens matematicas (Sankeys, P/Q/R-mode, correlacoes). Original preservado pra leitura etnografica
- [x] **Voice mode classificacao** (nb 17): `chatgpt_voice_candidates.parquet`, 4 niveis (full_voice/mostly_voice/mixed/occasional), `has_manual` flag

### Serie canonica (`notebooks/main/`, validada frase a frase em 1a pessoa)

- [x] **00-genese-storyline.md** — Parte I (gestacao conceitual) + Parte II (viabilidade da coleta, 26-31/mar) + coda
- [x] **01-padronizacao-storyline.md** — 7 blocos cronologicos (schema base → fixes 13/abr)
- [x] **02-categorizacao-storyline.md** — 3 blocos + coda (rodada 1 PG → rodada 2 topic → V3/nb13/nb15 granularidade assimetrica). 3.268 human_ai 100% categorizadas
- [x] **03-metodologia-storyline.md** — 6 blocos + matriz epistemologica (von Foerster, Latour, Knorr-Cetina, Peladeau)
- [x] **04-analise-storyline.md** — 10 blocos + sintese: framework Cattell × tecnicas × espelho/janela. 5 notebooks executores em `analysis/main-04/`

### Bugs resolvidos

- [x] **Voice mode no API ChatGPT** (premissa invertida 23/abr): API retorna `audio_transcription` completo via `parts` (dicts). 131 transcripts em 9 convs. Parser do filho rewrite #29 absorve. Memory `project_chatgpt_voice_not_bug` (consolidado no buffer pro filho)
- [x] **`src/merge.py:54` keep="last"**: fix de parser propaga sem apagar unified manualmente
- [x] **Claude Code parser: user msgs ausentes em sessoes curtas**: 238 sessoes human_ai corrigidas, 10.7k msgs recuperadas. CC: 404 → 474 human_ai
- [x] **Parquets duplicados no merge acumulativo**: 4 tabelas nao deduplicavam, runs acumulavam duplicatas. Fix com chaves compostas pra todas as 7 tabelas
- [x] **Timezone fix** (13/abr): todos parsers normalizam pra BRT naive via `BaseParser._ts`. Patch gemini acc-1 (+03:00 → -03:00). Detalhes: `docs/research/timezone-fix-historico.md`
- [x] **CC orphan subagents**: 352 stubs human_ai (13/jan-28/fev/2026, JSONL raiz perdido upstream) reconstruidos via `~/.claude/usage-data/session-meta/`. +1.723 subagents ai_ai. Berco do post LinkedIn (25/fev) recuperado
- [x] **Multi-membership leaks**: resolvido via camada complementar (entity_hierarchy_consolidated)

### USP/MBA provas workflow (24/abr/2026)

- [x] Script `scripts/generate_usp_provas_md.py` — gera mds de prova a partir de chats claude_ai + gabarito oficial USP
- [x] 3 mds PREMIUM + 12 mds CHAT_BASED + 24 imagens webp distribuidos em `<aula>/tests/attachments/`
- [x] Doc: `docs/usp-mba-provas-workflow.md`
- [x] Vault externo `/Users/mosx/Desktop/Data Science & Analytics/` atualizado
- [ ] **Pendente**: Multinivel II (14/04/2026) — prova ainda nao feita. Quando rodar, executar o script com nova entrada

### Data-profile (`notebooks/data-profile/`)

- [x] Template padronizado com 15 secoes
- [x] Modulo compartilhado `src/notebook_config.py`
- [x] 18 notebooks: 1 geral + 3 por tipo (web-chat, web-rag, cli) + 9 por ferramenta + 5 por subconta

### Documentacao

- [x] `docs/research/inventario-fontes.md` — detalhes de cada fonte, excecoes
- [x] `docs/research/fundamentacao-teorica.md` — CA, HAI, autoetnografia + 4 metodos autoetnograficos + Mixed Analysis
- [x] `docs/research/framework-analitico.md` — Cattell × tecnicas × espelho/janela
- [x] `docs/research/serie-canonica-como-dado.md`
- [x] `docs/research/metodologia-categorizacao-granularidade-assimetrica.md`
- [x] `docs/research/timezone-fix-historico.md`
- [x] `docs/research/filesystem-chat-inputs-registry.md` (rolling)

### Cleanup pos-migracao (2026-05-04)

- [x] Deletados ~24k linhas de codigo de captura/parse/merge (15 commits granulares)
- [x] CLAUDE.md reescrito (372 → 142 linhas) refletindo consumer+analise
- [x] README.md reescrito
- [x] 15 memories tratados (11 consolidados no filho, 4 obsoletos deletados)
- [x] Buffer com 12 docs e findings entregue ao filho em `docs/research/migration-from-analysis-2026-05-04/`
- [x] Wrapper CLI `scripts/search-conversations.py` pra consulta cross-projeto
- [x] CLAUDE.md do plugin Qualia Coding instruido a consultar a base unified

---

## Pendente — Enrichment

Dois tipos de enrichment com arquiteturas diferentes:

**Algoritmico** (recalculavel, roda no pipeline pos-merge — pipeline mora no filho):
- [x] **episode_id** — 863 pares de comparative prompting. Deteccao via rapidfuzz (>=70%, msgs user >20 chars). Pares mais frequentes: ChatGPT × Claude.ai (184), ChatGPT × Qwen (111), DeepSeek × ChatGPT (102). Analise no nb 08
  - [ ] Calibrar threshold (validar amostra 70-80%) — #22
  - [ ] Rodar `validate_episode_window.py` e definir offset ideal — #22
  - [ ] Integrar no pipeline do filho — #22

**Curado** (decisao humana, persiste em `data/curated/`, NUNCA sobrescrito):
- [ ] **topic_id** — agrupar conversas que sao continuacao do mesmo assunto em chats diferentes. Hipotese: fragmentacao por limite de contexto. Comparar pre/pos Claude Code 1M — #23
- [ ] **Refatorar estrutura: sub_sub como topic primario** — sub_sub eh o topic funcional primario, sub virou agrupador, entity virou scaffolding/container. Hierarquia nominal invertida em relacao a hierarquia lida. Refatorar antes da rodada 3 — #4
- [ ] **Passada de codificacao (rodada 3)** — atribuir codes finos por conversa. Usar domains como gancho. Exportar parquets V3 finais. Depende de #4
- [ ] **Consolidar modelo V3** — alternativa ao atual. Reclassificar 152 topics como domains com natureza. Separar codes (dev, documentation, UX Research). Montar hierarquia parent/child — #24

---

## Pendente — Serie canonica

- [x] **00-home** — feito 2026-05-09 (#21). Indice com numeros vivos, 5 storylines, mermaid de origem do dado, agent_memories listada
- [ ] **05-analise** (opcional) — aprofundamentos. Drafts em `_backup-*` sao IA-gerados, NAO autoridade

---

## Pendente — EDA com dados CLI

- [ ] **Analise de subagents** (#25): padroes de delegacao AI-AI, modelos usados (opus vs haiku vs sonnet), profundidade de nesting, tipos de trabalho delegado
- [ ] **Comparative prompting expandido** (#26): incluir CLIs na deteccao

---

## Pendente — Cruzamento temporal

- [ ] **Sobrepor timeline Archaeologist + AI + Qualia** (#27). Tres camadas temporais: Archaeologist (2003-2022, 392 projetos, 21 anos) + parsers AI (2022-2026) + Qualia repo (2024-2026, 612 commits). Cruzamento previsto no `genealogia-intelectual-briefing.md` do Archaeologist, nao executado

---

## Fios soltos (ideias e achados pra revisitar)

Nao sao tarefas — sao anotacoes de coisas que surgiram no processo e podem virar algo.

- **Literate Programming** — conceito apresentado pelo Claude em 23/nov/2025 durante WhatsApp Wrangler. Knuth 1984 → Sweave → knitr → RMarkdown → Quarto. Constitutivo do trabalho mas nunca mais reapareceu nos chats. Potencial ponte entre design e data science
- **Export friction OpenAI** — achado etnografico: friccao extrema pra exportar dados, dark pattern, 87% dos dados invisiveis sem workaround. Documentado em `docs/research/diario-export-chatgpt-2026-03-27.md`. Janela GDPR adicional 27/abr — registrada em `docs/research/filesystem-chat-inputs-registry.md`
- **2 DALL-E standalone sem URL** — imagens no zip do export OpenAI, nao abertas. Verificar se vale manter no dataset
- **Projetos Claude.ai deletados** — "Second Brain" e "Heatmaps" deletados pelo usuario, "How to use Claude" e lixo. Permanecem no raw, ignorados no pipeline
- **Subagents como fenomeno** — 98.7% das sessoes Claude Code usam delegacao. 1.767 sessoes AI-AI. Padrao de trabalho: humano decide, AI orquestra, subagents executam. Lente pra analise de agentividade e automacao — vai pra #25
- **Metodo invariante** — "desestruturado → pipeline → padroes → nomeacao" — mesmo gesto em todos os projetos (Archaeologist, Qualia, este). Possivel achado transversal
- **episode_id sem janela: dois fenomenos** — sem restricao de dia encontra 2.503 pares (vs 894 com mesmo dia). Dois fenomenos distintos: (1) comparative prompting real (<24h, 979 pares, score 93-98%) e (2) repeticao tematica (>7 dias, 1.399 pares, score 73-77%). O bloco 3-12 meses (806 pares) sao temas recorrentes do usuario ao longo de meses. Decisao: manter janela. Repeticao tematica pode virar enrichment proprio (`theme_recurrence_id`). Analise no nb 13
- **Claude Code Insights facets como enrichment** — `/insights` gerou 471 JSONs em `~/.claude/usage-data/facets/` com avaliacao AI-gerada (goal, outcome, friction, satisfaction). Camada de enrichment, nao fonte nova. 206 matcham com unified (de 2.241 CC), 265 sao de OUTROS projetos (Qualia, dashboards trabalho). Achados: AI como codificador qualitativo produz taxonomia instavel (bug_fix vs bug_fixing); auto-avaliacao com vies; os 265 expandiriam cobertura. Lugar natural: `data/curated/insights_facets.parquet`, script simples
- **Cross-pollination entre plataformas** — ideia: rastrear como outputs de um chat viram inputs em outro (prompt reutilizado, resposta copiada como contexto). Sinal de como o usuario "metaboliza" respostas de AI entre ferramentas. Complementa episode_id

---

## Lacunas conhecidas nos dados (nao bloqueiam)

| Fonte | Lacuna | Impacto |
|---|---|---|
| DeepSeek | Attachments em 44 msgs nao extraidos | Baixo — texto principal preservado |
| Qwen | Token counts e reasoning_content nativos no raw | Medio — enriqueceria analise |
| Claude.ai | Model pode ser None no export | Baixo — campo extraido quando disponivel |
| Codex | Tokens absolutos nao disponiveis (so rate limits %) | Medio — sem analise de custo |
| ChatGPT | Gap mai-out/2025 no export Chrome | Medio — exports manuais MD compensam parcialmente |
| NotebookLM | 2 notebooks inacessiveis (compartilhados) | Baixo — 147/149 ok |
| Copilot/Bing | Dados permanentemente perdidos (retencao 90 dias) | Alto — irrecuperavel |
| Cursor IDE | Sessoes perdidas, 1 transcript sobreviveu | Alto — irrecuperavel |
| Gemini acc-1 | Parser scraper perdeu anexos em alguns turns 1 (caso conhecido: `pessoal_4673fe8a21201b6d` 25/fev — v5 do post LinkedIn com ~1.8k chars exportado como 39 chars) | Medio — conteudo real do prompt invisivel no dataset |
| Claude Code | **Mensagens intermediarias** de 352 sessoes orfas (13/jan-28/fev/2026) perdidas — JSONL raiz sumiu upstream. So first_prompt + stats + subagents recuperados (stub parent). Marcadas com `title LIKE '[orphan parent%'` | Medio — conteudo da conversa principal invisivel, mas contexto preservado |

---

## Base atual (2026-05-09, pos-DVC update do filho 2026-05-07)

| Metrica | Valor | Delta vs 2026-05-04 |
|---|---|---|
| Fontes | 12 | +2 (Grok 09/mai, Kimi 09/mai) |
| Conversas (human_ai) | 3.676 | +474 |
| Conversas (ai_ai / subagents) | 4.054 | +2.287 |
| Total conversas | 7.730 | +2.761 |
| Total mensagens | 294.347 | +133.040 |
| Total tool events | 169.184 | +88.557 |
| Memorias persistentes do agente (`agent_memories`) | 253 | +253 (tabela auxiliar nova 2026-05-07) |
| Projects linkados (`conversation_projects`) | 36 distintos / 1.876 convs (24 nativos ChatGPT/Claude + 16 path-mapping CC + 6 override) | esquema reconciliado no filho |
| Periodo | 2022-12-21 → 2026-05-07 | +2 meses |
| Testes (pos-cleanup) | 17 (`tests/test_db.py` + `tests/features/`) | — |
| Notebooks main (`.qmd` executavel) | 1 (00-home) | — |
| Notebooks main (storylines `.md`) | 5 (00-genese, 01-padronizacao, 02-categorizacao, 03-metodologia, 04-analise) | — |
| Notebooks data-profile | 18 (1 geral + 3 consolidados + 9 por ferramenta + 5 por subconta) | — |
| Notebooks EDA | 5 (08, 09, 14, 15, **16-agent-memories**) | +1 |
| Notebooks qualitizing | 5 (10, 11, 12, 13, 14) | — |
| Notebooks enrichment | 18 | — |
| Notebooks analysis/main-04 | 5 (P-mode, Q-mode, R-mode, Sequential, Platform Signatures) | — |
| Parquets curados | 10 (`enriched_projects`, `enriched_accounts`, `enriched_models`, `enriched_modes`, `generated_titles`, `topics_vocabulary`, `conversation_topics`, `entity_hierarchy`, `entity_hierarchy_consolidated`, `chatgpt_voice_candidates`) | +4 |
