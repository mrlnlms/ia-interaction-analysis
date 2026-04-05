# Enrichment de Project — Registro de processo

Data: 01/abr/2026
Sessao: mapeamento de project_group cross-plataforma (continuacao do data-profiling-enrichment)

---

## 1. Contexto

Este documento continua o registro iniciado em `data-profiling-enrichment.md`, que cobriu o enrichment de 4 campos (title, model, account, mode) ate 100% de cobertura. O campo `project` era o ultimo pendente — e o mais complexo.

O campo `project` indica a qual projeto ou contexto de trabalho uma conversa foi associada. Diferente dos outros campos (que tinham regras algoritmicas claras), `project` e fundamentalmente uma questao de *significado*: o mesmo projeto pode aparecer como path no filesystem, nome de pasta na interface, ou simplesmente nao existir no export.

## 2. Estado inicial — uma fragmentacao em 5 camadas

| Fonte | Conversas | Cobertura | Situacao |
|---|---|---|---|
| Claude Code | 2.174 | 99.9% | Path completo do filesystem (41 paths distintos) |
| Codex | 104 | 100% | Idem (12 paths) |
| Gemini CLI | 9 | 100% | Mix de paths + hashes opacos (7 valores) |
| ChatGPT | 1.188 | 87.7% | 47 projetos nativos, 146 conversas orfas |
| Claude.ai | 997 | 0% | Export **nao inclui** a relacao conversa-projeto |
| Qwen, DeepSeek, Perplexity, Gemini, NotebookLM | 496 | 0% | Plataformas sem conceito de projeto |

Cinco situacoes completamente diferentes exigindo cinco abordagens diferentes.

## 3. Claude.ai — recuperacao manual de uma lacuna do export

O export do Claude.ai inclui projetos (tabela `project_metadata` com 82 projetos, nomes, descricoes, system prompts) e inclui conversas, mas **nao diz qual conversa pertence a qual projeto**. A relacao e simplesmente omitida.

Para recuperar essa informacao, foi feito um processo manual em sessao anterior:

1. Entrar em cada projeto na interface web do Claude.ai
2. Copiar os titulos das conversas visiveis
3. Usar um LLM para fazer match entre titulos copiados e `conversation_id` no dataset exportado
4. Registrar o match na tabela `conversation_projects` com `tagged_by = claude_ai_native`

**Resultado:** 385 conversas linkadas a 72 projetos (38.6% do total). As 612 restantes nao pertencem a nenhum projeto na plataforma.

O notebook de enrichment inclui links clicaveis (`claude.ai/project/{id}`) pra cada projeto, permitindo verificacao direta na interface.

## 4. A estrategia: project_group como camada de normalizacao

O insight central foi que nao bastava preencher o campo `project` — era preciso uma camada acima que **agrupasse projetos equivalentes entre plataformas**. O mesmo trabalho aparecia como:

- `ObsidianQDA` (Claude.ai)
- `MOSx QDA CodeMirror` (ChatGPT)
- `/Users/mosx/Desktop/obsidian-plugins-workbench/.obsidian/plugins/obsidian-qualia-coding` (Claude Code)
- `/Users/mosx/Desktop/qualia-coding` (Codex)

Tudo isso e **Obsidian Qualia Coding** — o mesmo projeto em 4 plataformas com 4 nomes diferentes.

A solucao: campo `project_group` que preserva o valor original mas agrupa por contexto real. Suporta multi-membership (virgula = pertence a ambos): "Coderr" e tanto Estapar quanto GT Mixed Analysis.

## 5. O processo — fonte a fonte, bloco a bloco

### 5.1 Dinamica de trabalho

O mapeamento foi inteiramente conduzido pelo pesquisador, em ciclos rapidos:

1. **Notebook mostra os dados** — tabela com projetos, quantidades, datas, links
2. **Pesquisador classifica** — "esses 5 vao pra My Projects"
3. **Registro imediato** — adicionado no de/para, renderizado, progresso atualizado ("X de Y mapeados")
4. **Tabela de pendentes** — mostra o que falta, servindo como checklist vivo
5. **Repetir** ate zerar

Cada fonte teve suas tabelas com duas views (tabs): por quantidade de conversas e por data de criacao. Isso permitia ao pesquisador tanto identificar os maiores projetos rapidamente quanto reconstruir a cronologia.

### 5.2 Claude.ai — 72 projetos → 18 groups

Mapeamento direto: o pesquisador ja conhece seus projetos. A tabela com links clicaveis permitiu verificar casos duvidosos diretamente na interface. Exemplos de agrupamento:

- "Hp Final Vamo Ve", "My projects", "Projects (2025 and OpenSource)", "HP", "Me, myself and I", "my dbs", "Teste novo", "PKM-Ontolgy" → **My Projects** (8 projetos, catch-all de gestao pessoal)
- "Total Survey Quality Assessment (TSQA) V1", "Survey Quality", "Survey Quality - Project Consolidation", "Power Analysis - Trilha de Engajamento (Smiles)" → **TQSA** (4 projetos, um unico esforco de pesquisa)
- "Club Smiles - Analise Qualitativa", "Club", "beneficios", "club-sintese", "Club Questions", "Q4", "NLP", "Club++", "analise de clusters" → **Club Smiles** (9 projetos, fragmentacao tipica de trabalho longo)

### 5.3 ChatGPT — 47 projetos → 23 groups

Projetos nativos do ChatGPT, com nomes mais legiveis. Mesmo fluxo, com mais projetos profissionais (Dasa, Sicredi, Print Meiuca) refletindo o periodo pre-CLI.

Multi-membership apareceu aqui: "DataTransf Toolbox" serve DataLab, Estapar e Eduzz NPS simultaneamente. "Coderr" e Estapar + GT Mixed Analysis.

### 5.4 Gemini CLI — 7 paths → 5 groups

Os 3 paths reais foram diretos. Os 4 hashes opacos exigiram inspecao do conteudo das conversas:

- Hash `2964ddf0...` → conversa sobre "plugin qualia-coding" → **Obsidian Qualia Coding**
- Hash `cda840e0...` → "analise geral do projeto observatorio-voc" → **Observatorio**
- Hash `f84117b2...` → "examine o projeto do deepvoc" → **DeepVoC**

### 5.5 Codex — 12 paths → 10 groups

Paths do filesystem, maioria direto. Dois paths ambiguos (`/Users/mosx/Desktop/local-workbench/obsidian` e `/Users/mosx/Desktop`) exigiram inspecao de conteudo — eram testes/exploracao do Codex, mapeados como **CLI Exploration**.

### 5.6 Claude Code — 41 paths → o caso mais complexo

A maioria dos paths era direta (plugins Obsidian, notion-projects, DeepVoC). A complexidade veio dos paths raiz:

**`/Users/mosx/Desktop/local-workbench/dev/obsidian/plugins/Main`** (285 sessoes) — workspace principal de desenvolvimento, todo sobre Obsidian Qualia Coding (QDA porting, CodeMarker).

**`/Users/mosx`** (162 sessoes) — 160 sessoes de 14/mar, maioria com 1-2 mensagens. Das 15 com conteudo real, 13 eram perguntas rapidas sobre APIs do Obsidian (requestUrl, file-open, CM6 decorations). 1 era limpeza de disco (Personal), 1 era sessao sem contexto (CLI Exploration).

**`/Users/mosx/Desktop`** (236 sessoes) — o mais misturado. 22 sessoes human_ai com conteudo diverso: Archaeologist (exploracoes do notion-projects), /insights (relatorios de uso do Claude Code), GAS (clasp setup), brainstorming de transcricao, backup de perfil, exploracao de scrapers, pensamento sistemico. Cada uma mapeada individualmente por `conversation_id`.

Para os paths raiz, subagents (ai_ai) herdam o grupo do parent via `parent_session_id`. Sessoes sem parent recebem o grupo fallback do path.

**Decisao: excluir ai_ai das visualizacoes.** Claude Code tem 1.767 sessoes ai_ai vs 404 human_ai. Incluir subagents distorce contagens e duracoes — um projeto com 5 sessoes humanas mas 200 subagents pareceria mais ativo do que realmente foi.

## 6. Resultado: 37 project_groups

### Distribuicao por alcance cross-plataforma

| Alcance | Groups | Exemplos |
|---|---|---|
| 3+ plataformas | 5 | Club Smiles, GT Mixed Analysis, My Projects, Obsidian Qualia Coding, Qualia Core (+transcript) |
| 2 plataformas | 12 | CLI Exploration, DataLab, Ernesto, Estapar, Estatistica e Teoria, Observatorio, Obsidian Mirror Plugin, Onboarding Smiles, Personal, Sicredi, Studies, Whatsapp Interaction |
| 1 plataforma | 20 | AI Interaction Analysis, Academics, Caju, Dasa, DeepVoC, Eduzz NPS, GAS, Heatmap, Indrive Try, etc. |

### O que o gantt revela

O grafico de timeline (barras) mostra a duracao dos projetos. Mas o grafico de **pontos** (atividade real por dia) e mais revelador:

- **Obsidian Qualia Coding** e o projeto dominante — atividade densa concentrada em fev-mar/2026, quase exclusivamente via CLI
- **GT Mixed Analysis** atravessa toda a timeline (mai/2025 a mar/2026), mas com atividade esparsa — e o fio condutor academico
- **Sicredi** e **Club Smiles** sao clusters profissionais densos com inicio e fim mais definidos
- **My Projects** aparece em todas as plataformas — e o catch-all de gestao pessoal e exploracao
- **ChatGPT** concentra os projetos profissionais mais antigos (Dasa, InDrive, Print), enquanto os **CLIs** sao mais recentes e tecnicos

### Taxonomia por natureza

Os 37 groups se organizam em categorias emergentes:

- **Desenvolvimento Obsidian** (4): Qualia Coding, Mirror Plugin, e2e test kit, Vault Exploration
- **Projetos profissionais** (10): Sicredi, Club Smiles, Onboarding Smiles, Dasa, InDrive, Print Meiuca, Unimed Meiuca, Caju, Eduzz NPS, TCC Mercado Pet
- **Pesquisa/academico** (6): GT Mixed Analysis, TQSA, Studies, Estatistica e Teoria, Academics, Onboarding More
- **Projetos de dados** (5): DataLab, Observatorio, DeepVoC, Whatsapp Interaction, AI Interaction Analysis
- **Codigo/ferramentas** (4): Estapar, Qualia Core (+transcript), GAS, GAS + Datalab
- **Pessoal/meta** (4): My Projects, Personal, Work, CLI Exploration
- **Pontuais** (4): Ernesto, Heatmap, Youtube_Gemini Skill

## 7. Principios adicionais que emergiram

### 7.1 So o pesquisador sabe o que e o que

"CHURN-AUTO e Club Smiles." "code-maker_v2 e Obsidian Qualia Coding." "Estiqye e Ernesto." Nenhum algoritmo descobre isso — e memoria contextual do pesquisador sobre seus proprios projetos. O papel da AI aqui foi logistico (mostrar dados, registrar decisoes, renderizar), nao classificatorio.

### 7.2 Paths raiz exigem inspecao caso a caso

Paths genericos (`/Users/mosx`, `/Users/mosx/Desktop`) acumulam sessoes de projetos diferentes. A unica solucao e ler o conteudo de cada uma e mapear por `conversation_id`. Isso e trabalhoso mas necessario — agrupar tudo como "Desktop" perderia informacao.

### 7.3 Multi-membership e real

Projetos nao existem em silos. Ferramentas de data cleaning servem a Estapar, DataLab e Eduzz NPS ao mesmo tempo. O "Coderr" nasceu como prototipo de codificacao (Estapar) e evoluiu pro GT Mixed Analysis. Representar isso com virgula no campo e inelegante mas honesto.

### 7.4 ai_ai distorce mais do que informa (nesta camada)

Subagents multiplicam a contagem de sessoes por 4-5x sem adicionar informacao de projeto — sao executores de subtarefas do mesmo contexto. Filtra-los das visualizacoes de projeto e essencial pra nao criar ilusao de atividade.

### 7.5 A fragmentacao e o dado, nao o problema

72 pastas no Claude.ai, 47 no ChatGPT, 41 paths no Claude Code — que colapsaram em 34 groups. Isso nao e desorganizacao: e o rastro natural de quem pensa criando espacos. Cada pasta nova era um ato de "isso merece seu proprio contexto". O enrichment nao corrigiu uma bagunca — ele revelou a estrutura subjacente que ja existia na cabeca do pesquisador.

### 7.6 O gradiente profissional → pessoal → tecnico e temporal

ChatGPT concentra projetos profissionais mais antigos (Sicredi, Dasa, InDrive, Print Meiuca — todos pre-2025). Claude.ai e a transicao (TQSA, Club Smiles, Onboarding Smiles misturados com GT Mixed Analysis). Os CLIs sao quase exclusivamente tecnicos e recentes (Obsidian plugins, 2026). A migracao de plataforma nao foi aleatoria — acompanhou uma mudanca no tipo de trabalho.

### 7.7 Os 5 groups que atravessam 3+ plataformas sao as linhas estruturantes

Club Smiles, GT Mixed Analysis, My Projects, Obsidian Qualia Coding, Qualia Core (+transcript). Nao sao tarefas — sao linhas de trabalho que sobrevivem a mudanca de ferramenta. O GT Mixed Analysis e o mais revelador: comeca no ChatGPT como "Programa Pesquisa Grounded Theory", passa pelo Claude.ai como "Prof. MM" e "QQ-Update", e termina nos CLIs como paths em `/local-workbench/My PROJECTS/Mixed methods`. O mesmo fio em 3 nomes, 3 plataformas, ~12 meses.

### 7.8 A assimetria human_ai vs ai_ai e conceitual, nao so tecnica

404 sessoes humanas vs 1.767 subagents no Claude Code — 81% das sessoes CLI sao maquina falando com maquina. Se o estudo e sobre interacao humano-AI, esses 81% sao uma camada diferente: nao sao conversas, sao execucao delegada. O project_group mapeia intencao humana, nao volume computacional. Excluir ai_ai das visualizacoes de projeto e uma decisao conceitual, nao apenas tecnica.

### 7.9 A plataforma dificulta o estudo de si mesma

O export do Claude.ai omite a relacao conversa↔projeto. Nao e um bug — e uma decisao de produto que cria um buraco no dataset. O pesquisador teve que reconstruir manualmente o que a plataforma sabe mas nao exporta. Num estudo sobre interacao humano-AI, o fato de que a propria AI dificulta o estudo de si mesma e um achado etnografico.

### 7.10 Os 34 groups sao uma primeira camada — nao a definitiva

Alguns groups agregam demais. "Studies" no ChatGPT (154 conversas) abarca temas intelectuais diversos que nao sao necessariamente o mesmo projeto. Paths CLI como `/Users/mosx/Desktop` acumulam sessoes de contextos diferentes — a pasta nao diz muito sobre o projeto quando o usuario sai da raiz dela pra atacar outros assuntos. E multi-memberships como "Estapar, GT Mixed Analysis" indicam que a granularidade de project_group pode nao capturar a realidade de conversas que transitam entre contextos.

Uma segunda rodada — esmiucando os chats dentro de cada group — e necessaria pra identificar onde o agrupamento e preciso vs. onde e um catch-all. Isso evoluiria num novo notebook que refinaria este trabalho, possivelmente reclassificando conversas individuais dentro de groups que se revelarem heterogeneos demais.

## 8. Artefatos produzidos

| Artefato | Caminho | Descricao |
|---|---|---|
| Notebook enrichment | `notebooks/enrichment/04-project-enrichment.qmd` | Mapeamento completo com de/para, consolidados e gantts por fonte |
| Backup do draft inicial | `notebooks/enrichment/04-project-enrichment.qmd.bak` | Primeira versao (descartada, substituida por abordagem incremental) |
| Este registro | `docs/research/project-enrichment-process.md` | Documentacao do processo |

**Nota:** o parquet `data/curated/enriched_projects.parquet` ainda nao foi gerado — o mapeamento esta no notebook como lista Python. O save sera feito apos a revisao dos 37 groups pelo pesquisador.

## 9. Estado pos-rodada 1

Rodada 1 concluida com reconciliacao de duplicatas (DataLab + Datalab + GAS → DataLab GAS). Resultado: **34 project_groups**.

### Cobertura de project_group por plataforma (antes → depois)

| Fonte | Conversas | Antes (project) | Depois (project_group) | Delta |
|---|---|---|---|---|
| Claude Code (human_ai) | 404 | 401 (99.3%) | 404 (100%) | +3 |
| Codex | 104 | 104 (100%) | 104 (100%) | — |
| Gemini CLI | 9 | 9 (100%) | 9 (100%) | — |
| ChatGPT | 1.188 | 1.042 (87.7%) | 1.042 (87.7%) | — |
| Claude.ai | 997 | 0 (0%) | 385 (38.6%) | +385 |
| Outras 5 web | 496 | 0 (0%) | 0 (0%) | — |
| **Total** | **3.198** | **1.556 (48.7%)** | **1.944 (60.8%)** | **+388** |

**Nota:** o ChatGPT nao ganha conversas novas — as 1.042 ja tinham project nativo, agora tem project_group tambem. As 146 orfas continuam sem. Claude.ai ganha 385 via conversation_projects. As 5 fontes web permanecem sem projeto.

## 10. Rodada 2 — dissecacao e modelo de topics

A rodada 2 evoluiu de "esmiucar groups" para um modelo de camadas hierarquicas. Em vez de mover conversas entre groups (abordagem de overrides que se mostrou errada), o project_group permanece estavel e uma nova camada `topic` e atribuida dentro dele.

Hierarquia: `group_type → project_group → topic (topic_type, [topic_secondary]) → project (plataforma) → conversas`

Notebook: `notebooks/enrichment/05-project-enrichment-v2.qmd`
Doc de processo: `docs/research/processo-dissecacao-topics.md`

Progresso: **rodada 2 completa + normalizacao (05/abr/2026)** — 39 groups dissecados, 152 topics no vocabulario unificado, parquets exportados. Ver doc de processo para detalhes.

## 11. Artefatos produzidos — rodada 2

| Artefato | Caminho | Descricao |
|---|---|---|
| Notebook enrichment v2 | `notebooks/enrichment/05-project-enrichment-v2.qmd` | Dissecacao + normalizacao, tabelas resumo, export |
| Topics vocabulary | `data/curated/topics_vocabulary.parquet` | 152 topics, 16 topic_types |
| Conversation topics | `data/curated/conversation_topics.parquet` | 3.535 registros (2.010 primary + 1.525 secondary) |
| Doc de processo | `docs/research/processo-dissecacao-topics.md` | Evolucao conceitual, merges, normalizacao |

Os parquets curados sao complementares (JOIN por conversation_id):
- `enriched_projects.parquet` → project_group (rodada 1)
- `topics_vocabulary.parquet` → vocabulario de topics (rodada 2)
- `conversation_topics.parquet` → assignments primary + secondary (rodada 2)

## 12. Problema em aberto — hierarquia de topics

Os 152 topics sao flat — nao ha relacao hierarquica entre eles. Mas o conteudo exige uma taxonomia com N niveis que variam por dominio. Exemplo: `Bayesian Inference` (nivel granular) → `Inferencial` → `Estatistica Avancada` → `Estatistica` → `Metodologia` (nivel macro).

Os topics com 1 ocorrencia (ex: `sensory-analysis`, `text-classification`) nao sao ruido — sao o nivel mais fino do corpus, semantico ao conteudo real da conversa. A granularidade e o dado; os niveis acima sao agregacoes analiticas.

O `topic_secondary` foi uma tentativa de capturar a relacao entre niveis, mas limitado a 1 valor. O modelo real exige que cada topic conheca seu(s) parent(s) numa taxonomia — e nem sempre e arvore pura (um topic pode ter multiplos parents, ex: MCA e tanto Estatistica Multivariada quanto Metodos Qualitativos). E um DAG (grafo aciclico dirigido).

Proximo passo: discussao conceitual sobre a estrutura da taxonomia em notebook dedicado.

## 13. Proximos passos

1. **Discussao e revisao dos topics** — novo notebook que lê os parquets e apresenta os dados pra discussao conceitual sobre hierarquia e agrupamento
2. **Conversas orfas — rodada 3** — ~1.254 conversas sem project_group
3. **Visualizacoes** — Sankey, timeline de topics, rede de co-ocorrencia
