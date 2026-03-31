# Backlog do Projeto

Estado em 30/mar/2026. Atualizar conforme itens forem concluidos.

---

## Concluido

### Pipeline de dados (Fases 1 + 2)

- [x] 7 parsers web: ChatGPT, Claude.ai, DeepSeek, Qwen, Perplexity, Gemini, NotebookLM
- [x] 3 parsers CLI: Claude Code, Codex, Gemini CLI
- [x] Subagents Claude Code com `interaction_type` (human_ai/ai_ai) e `parent_session_id`
- [x] Schema: Conversation, Message, ToolEvent, ConversationProject
- [x] Merge com deduplicacao por conversation_id, message_id, event_id
- [x] Copia incremental de dados CLI live (`scripts/copy_cli_data.py`)
- [x] Pipeline orquestrado (`scripts/run_pipeline.py`) com error handling por parser
- [x] 118 testes, 2 code reviews completos
- [x] DuckDB como camada de consulta sobre parquets

### Enriquecimento Fase 1

- [x] Projetos Claude.ai: 82 projetos, 385 conversas linkadas
- [x] Projetos ChatGPT: 48 projetos nativos, 1.042 conversas linkadas
- [x] ConversationProject unificado: 1.509 links cross-plataforma
- [x] NotebookLM: 144 guides + 1.306 sources
- [x] Tabelas auxiliares ChatGPT: DALL-E (17 geracoes) + Files (1.133 arquivos)
- [x] URLs em todas as conversas (2.649/2.651)
- [x] word_count em todas as mensagens

### EDA e analise (notebooks 00-11)

- [x] Streamgraph de atividade por fonte
- [x] Inventarios por fonte (7 notebooks)
- [x] EDA cross-plataforma: temporal, comparative prompting (863 pares)
- [x] 10 padroes analiticos
- [x] Arqueologia tematica: 14 temas, genealogia 24/mai-3/jun
- [x] Grafo genealogico conceitual

### Documentacao

- [x] `docs/pipeline-overview.md` — como funciona o pipeline (pra nao-tecnicos)
- [x] `docs/research/inventario-fontes.md` — detalhes de cada fonte
- [x] `docs/research/fundamentacao-teorica.md` — CA, HAI, autoetnografia

---

## Pendente

### Enrichment — campos derivados

Campos que podem ser calculados/derivados sobre a base existente sem mudar parsers.

- [ ] **episode_id** — linkar os 863 pares de comparative prompting detectados no EDA. Mesmo prompt enviado a multiplas plataformas no mesmo periodo. Usa rapidfuzz (>=70% similaridade). Permite analise de "como diferentes AIs respondem ao mesmo prompt".
- [ ] **topic_id** — agrupar conversas que sao continuacao do mesmo assunto em chats diferentes (fragmentacao de contexto). Requer heuristica por titulo + proximidade temporal.
- [ ] **Categorizar 606 conversas Claude.ai sem projeto** — CSV de candidatos ja gerado em `data/processed/claude_ai_project_candidates.csv`. Curadoria manual usando URLs clicaveis.

### EDA com dados CLI

Os notebooks 00-11 cobrem apenas Fase 1 (7 fontes web). Precisa de notebooks novos ou atualizados pra incluir as 3 fontes CLI e os subagents.

- [ ] Streamgraph atualizado com 10 fontes
- [ ] Padroes de uso de ferramentas: quais tools, frequencia, duracao (80k tool events)
- [ ] Analise de subagents: padroes de delegacao, modelos usados (opus vs haiku), profundidade de nesting
- [ ] Distribuicao de tokens por fonte CLI (Gemini CLI e Claude Code tem; Codex nao)

### Cruzamento temporal

- [ ] Sobrepor timeline do Archaeologist (392 projetos, 21 anos de codigo) com conversas AI e commits Qualia (612 backdated). Objetivo: visualizar a evolucao da pratica de programacao antes e depois de AI.

### Lacunas conhecidas (nao bloqueiam, mas podem ser revisitadas)

- [ ] DeepSeek: attachments em 44 msgs nao extraidos do raw
- [ ] Qwen: token counts e reasoning_content nativos no raw, nao extraidos
- [ ] Claude.ai model: campo existe mas pode ser None no export
- [ ] Codex: tokens absolutos nao disponiveis (so rate limits %)
- [ ] ChatGPT: gap mai-out/2025 no export da extensao Chrome
- [ ] NotebookLM: 2 notebooks inacessiveis (compartilhados com acesso revogado)

---

## Base atual (30/mar/2026)

| Metrica | Valor |
|---|---|
| Fontes | 10 |
| Conversas (human_ai) | 3.173 |
| Conversas (ai_ai / subagents) | 1.767 |
| Total conversas | 4.940 |
| Total mensagens | 160.501 |
| Total tool events | 80.487 |
| Projetos linkados | 130 (82 Claude.ai + 48 ChatGPT) |
| Periodo | dez/2022 - mar/2026 |
| Testes | 118 |
