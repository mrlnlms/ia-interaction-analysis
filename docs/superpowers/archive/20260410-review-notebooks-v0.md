# Review V0 — Notebooks do projeto

Data: 2026-04-10
Objetivo: revisar cada notebook, entender o que analisa, decidir o que fica e o que sai.

## Legenda de status

- **Mantém** — análise relevante pro artefato final
- **Referência** — útil como consulta, mas não entra no output
- **Descarta** — exploratório/superado, pode ir pro archive
- **Revisitar** — tem potencial mas precisa de ajuste

## Data-profile

| # | Notebook | O que analisa | Status | Notas |
|---|----------|--------------|--------|-------|
| 00 | consolidado-geral | Data profiling — schema (conversations, messages), cobertura dos 5 campos que variam entre fontes (title, model, account, mode, project), status de imputation pós-enrichment | Referência | Cobre o que faz sentido: campos que a fonte não exporta e precisam de imputation. Campos como role, content, token_count já vêm resolvidos no parsing. Temporalidade (distribuição de datas) é EDA, não profiling. Útil como data dictionary |
| 01 | consolidado-web-chat | Mesmo profiling do 00, filtrado pras 6 fontes web-chat | Referência | Mesmo template |
| 02 | consolidado-web-rag | Mesmo profiling, filtrado pra NotebookLM (3 contas) | Referência | Mesmo template |
| 03 | consolidado-cli | Mesmo profiling, filtrado pras 3 fontes CLI | Referência | Mesmo template |
| 04 | chatgpt | Profiling individual — ChatGPT | Referência | Mesmo template, SOURCE_FILTER por fonte |
| 05 | claude-ai | Profiling individual — Claude.ai | Referência | Mesmo template |
| 06 | qwen | Profiling individual — Qwen | Referência | Mesmo template |
| 07 | deepseek | Profiling individual — DeepSeek | Referência | Mesmo template |
| 08 | perplexity | Profiling individual — Perplexity | Referência | Mesmo template |
| 09 | gemini-web | Profiling individual — Gemini (2 contas) | Referência | Mesmo template |
| 09a | gemini-web-pessoal | Profiling individual — Gemini conta pessoal | Referência | Mesmo template |
| 09b | gemini-web-trabalho | Profiling individual — Gemini conta trabalho | Referência | Mesmo template |
| 10a | notebooklm-hello | Profiling individual — NotebookLM conta hello | Referência | Mesmo template |
| 10b | notebooklm-marloon | Profiling individual — NotebookLM conta marloon | Referência | Mesmo template |
| 10c | notebooklm-more-design | Profiling individual — NotebookLM conta more-design | Referência | Mesmo template |
| 11 | claude-code | Profiling individual — Claude Code | Referência | Mesmo template |
| 12 | codex | Profiling individual — Codex | Referência | Mesmo template |
| 13 | gemini-cli | Profiling individual — Gemini CLI | Referência | Mesmo template |

## EDA

| # | Notebook | O que analisa | Status | Notas |
|---|----------|--------------|--------|-------|
| 08 | eda-unified | EDA cross-plataforma: overview, streamgraph, volume, boxplot, ratio user/assistant, heatmap temporal, tendência semanal, cobertura de modes/thinking/tools/attachments, comparative prompting (863 pares), deep research | Mantém | Só 7 fontes web (pré-Fase 2). Seção 4 é profiling disfarçado de EDA. Seção 5 (comparative prompting) é achado original forte |
| 09 | eda-patterns | 10 padrões comportamentais: comprimento de prompt ao longo do tempo, 1-turno vs multi-turno, horários por plataforma, títulos como proxy de tema, idioma pt/en, tipo de abertura, anexos, chain-of-thought, adoção/abandono, mono vs multi-plataforma | Mantém | Só 7 fontes web. Cada seção responde uma pergunta sobre comportamento. Adoção/abandono e diversificação são achados fortes pra narrativa |
| 14 | overview-streamgraph | Streamgraph atualizado com 10 fontes + human_ai vs ai_ai. 8 variações do mesmo gráfico (wiggle, stacked, com/sem CLI, com subagents) + tabela mensal | Referência | Versão atualizada do streamgraph do 08. Notebook de visualização, não de análise |
| 15 | projetos-cross-plataforma | Mapeamento de projetos: cobertura por fonte, nativos ChatGPT/Claude.ai, CLI paths, sugestões NLP, conversas órfãs | Referência | Ponto de partida do enrichment (nbs 04, 05, 14, 15). Mapeia o problema, não resolve |

## Qualitizing

| # | Notebook | O que analisa | Status | Notas |
|---|----------|--------------|--------|-------|
| 10 | arqueologia-tematica | Rastreia primeira menção de 14 temas-chave nas conversas: análise qualitativa, temática, grounded theory, autoetnografia, CA, HAI, ENA, QDA/plugin, métodos mistos, quantitização, mixed analysis, Saldaña, journals, interação com AI como objeto | Mantém | Arqueologia intelectual — reconstrói a trajetória de pensamento via busca textual. Mostra quando e onde cada conceito apareceu pela primeira vez. Achado de pesquisa qualitativo |
| 11 | grafo-genealogico | Grafo de evolução conceitual: cadeia de ideias de Notion→Obsidian→plugins→QDA→teoria (29 nós, ~35 arestas). Zoom na construção do Foundations.md (127 convs em 7 dias, co-autoria distribuída com 4 AIs) | Mantém | Visualização narrativa forte. Hardcoded (matplotlib manual), não dinâmico. O "como" a ferramenta catapultou o pensamento |

## Enrichment

| # | Notebook | O que analisa | Status | Notas |
|---|----------|--------------|--------|-------|
| 01 | title-generation | Imputation — gera títulos via LLM pra conversas sem título (Codex 100%, Gemini CLI 100%, Claude.ai 18%, Claude Code 8%). Salva em data/curated/generated_titles.parquet | Referência | Processo de imputation, não análise. Output consumido pelo data-profile |
| 02 | model-enrichment | Imputation — preenche campo model via lookup bidirecional (conversations↔messages) e tratamento de irrecuperáveis. Salva em data/curated/enriched_models.parquet | Referência | Mesmo padrão: imputation de campo faltante |
| 03 | mode-enrichment | Imputation — preenche campo mode (NotebookLM 0%, ChatGPT chrome-ext 2%). Salva em data/curated/enriched_modes.parquet | Referência | Mesmo padrão |
| 04 | project-enrichment | Rodada 1 — mapeamento de project_group. Conversas agrupadas em ~39 groups cross-plataforma. Listas Python com o mapeamento completo | Referência | Superado pelo v2. Listas hardcoded, output persistido no nb 05 |
| 05 | project-enrichment-v2 | Rodada 2 — persiste enriched_projects.parquet (R1) + cria topics_vocabulary e conversation_topics (R2: 152 topics, primary/secondary). Parquets finais em data/curated/ | Mantém | Notebook que gera os 3 parquets curados. Ponto de referência pra todo o enrichment posterior |
| 06 | topic-review | Visão consolidada dos topics — cruza os 3 parquets curados com conversations. Dashboard de validação | Referência | Consulta, não produz dados novos |
| 07 | ontology-brainstorm | 3 versões do modelo taxonômico: V1 (hierarquia+facetas), V2 (Area→Domain→Codes), V3 (operacionalização). Diagramas Mermaid + tabelas. Exploração conceitual | Descarta | Superado pelo modelo de granularidade assimétrica (nb 13). Registro do pensamento, não do resultado |
| 08 | domain-consolidation | Tentativa de reclassificar 152 topics no modelo V3 (Area→Domain→Code). Abandonado em favor do modelo assimétrico | Descarta | Superado. Útil só como registro do caminho não tomado |
| 09 | sankey-workspace | Workspace de Sankeys Plotly pra validação visual da categorização. Múltiplas variações (platform→PG, PG→topics, invertido). Fixes de bugs de double-counting | Descarta | Exploratório, superado pelos sankeys do nb 13/14/15 |
| 10 | sankey-from-scratch | Sankeys partindo de dados raw (não curados): platform→native projects→PG→topics. Foco no problema "sem projeto" | Descarta | Superado. Exploração intermediária |
| 11 | sankey-echarts | Re-implementação em pyecharts (ECharts). Múltiplas variantes de layout (Sugiyama, barycenter, 4-col). O mais experimental dos sankeys | Descarta | Exploração técnica de layout. Nenhuma variante foi adotada como definitiva |
| 12 | duas-setas | Reset conceitual: modelo reduzido a 2 operações (juntar nomes diferentes = R1, separar nomes iguais = R2). Enforça "1 conversa, 1 entidade" | Mantém | Marco conceitual importante. A simplificação que desbloqueou o modelo assimétrico |
| 13 | entidades-assimetricas | Modelo de granularidade assimétrica: 3 modos (atômico/atômico+fases/balde), 7 mecanismos de override, hierarquia 4 níveis (PG→sub_sub→sub→entidade). Sankeys 7-12 | Mantém | Notebook central do enrichment. Define o modelo operacional |
| 14 | categorizacao-com-orfas | Extensão do 13: injeta órfãs como PG "Sem Projeto", bulk overrides pra ruído estrutural (empty convs, NotebookLM sources-only, DALL-E). Sankeys 12.A (5 níveis) e 12.B (4 níveis). Fotografia das órfãs | Mantém | Ponte entre modelo teórico (13) e operação (15) |
| 15 | estrategia-orfas | Classificação das 938 órfãs uma a uma. Override machinery completa, GT Lixo (182 convs), validação automática, 938/938 = 100% classificadas | Mantém | Notebook operacional final. Estado fechado 2026-04-09 |
| -- | data-treatment-flow | Diagrama Mermaid do pipeline completo (raw→parsed→unified→R1→R2). Documentação visual, sem código analítico | Referência | Puro diagrama de referência |
