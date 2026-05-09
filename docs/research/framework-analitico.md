# Framework Analitico — Taxonomia Epistemologica Aplicada ao Dataset

Mapeamento da taxonomia epistemologica (Cattell × tecnicas × tradicoes) desenvolvida no projeto GT Mixed Analysis, aplicada ao dataset deste projeto (AI Interaction Analysis) como base metodologica para a fase de analise (04-analise-storyline.md, pendente).

---

## 1. Contexto e posicionamento

### 1.1 De onde vem o framework

A taxonomia epistemologica foi articulada em 5/abr/2026 durante uma sessao de discussao sobre a genealogia do projeto GT Mixed Analysis, cruzando 123 conversas do proprio GT com 443 conversas do Qualia Coding. Os dois documentos que formalizam o framework estao em `~/Desktop/local-workbench/My PROJECTS/Mixed methods/2025-05-27 Mixed Methods - Data Transformation/`:

- **`CONCEPTUAL-SYNTHESIS.md`** (329 linhas) — costura entre von Foerster + Latour + Knorr-Cetina + Péladeau; distincao espelho/janela; violacao dos pressupostos como informacao epistemologica; matriz tecnica × R/Q em esboco.
- **`EPISTEMOLOGICAL-TAXONOMY.md`** (351 linhas) — desenvolvimento celula a celula da matriz tecnica × R/Q (Chi-quadrado desenvolvido como caso de estudo; ACM, Cluster, MDS, Sequential/Lag, CHAID, Frequencia descritiva pendentes).

Esses documentos sao insumo conceitual deste projeto, apesar de fisicamente pertencerem a outro (GT Mixed Analysis). A recursao metodologica: a teoria que o GT produziu vira lente pra analisar as proprias conversas que a produziram.

### 1.2 Por que aplicar este framework a este dataset

O dataset do AI Interaction Analysis, apos categorizacao (ver `02-categorizacao-storyline.md`), tem:

- **3.699 conversas human_ai** categorizadas em **hierarquia de 4 niveis** (project_group → entity → sub → sub_sub)
- **152 topics primarios + 1.525 secondaries** em vocabulario unificado (`topics_vocabulary.parquet`, `conversation_topics.parquet`)
- **~39 project_groups** cross-plataforma (`enriched_projects.parquet`)
- **entidades/sub/sub_sub** em `entity_hierarchy.parquet`
- **12 fontes** (9 web + 3 CLI) × **~3.4 anos** (dez/2022 — mai/2026) × **N=1**

> **Nota:** Grok e Kimi entraram no canon em mai/2026 com poucas conversas (15 no total). Aparecem nas analises Q-mode/cluster mas como pontos perifericos com baixa massa estatistica — possivelmente outliers nos dendrogramas ate ganharem volume. Categorizacao da hierarquia (entity_hierarchy) **ainda nao cobre** Grok/Kimi (3.067 convs categorizadas pre-update); analises que dependem de entity_hierarchy excluem essas duas fontes ate re-categorizacao.

E exatamente uma *"matriz retangular onde humanos categorizaram registros"*, caso em que a taxonomia epistemologica se aplica. Categorizar o proprio dataset reproduziu exatamente a estrutura que a taxonomia descreve teoricamente.

---

## 2. Os seis modos de Cattell (1952)

Raymond B. Cattell (psicometrista, 1952) formalizou **seis modos de fatoracao**, cruzando tres dimensoes — pessoas × variaveis × ocasioes — pra identificar que tipo de estrutura cada analise revela:

| Modo | Unidade de analise | Fixo | Varia | Pergunta central |
|---|---|---|---|---|
| **R** | Variaveis | Pessoas, ocasioes | Variaveis | "Quais variaveis andam juntas?" |
| **Q** | Pessoas | Variaveis, ocasioes | Pessoas | "Quais pessoas se parecem?" |
| **P** | Variaveis ao longo do tempo (1 pessoa) | Pessoa | Variaveis, ocasioes | "Como as variaveis evoluem ao longo do tempo nesta pessoa?" |
| **O** | Ocasioes (1 pessoa) | Pessoa, variaveis | Ocasioes | "Quais momentos no tempo se parecem?" |
| **T** | Pessoas ao longo do tempo | Variaveis | Pessoas, ocasioes | "Quais pessoas mudam junto ao longo do tempo?" |
| **S** | Variaveis num ponto no tempo | Ocasiao | Variaveis, pessoas | "Como variaveis se relacionam num snapshot?" |

R-mode e Q-mode sao os mais usados na literatura de mixed methods — a distincao e formalizada por Péladeau (2021, Cap 5 do *Routledge Reviewer's Guide to Mixed Methods Analysis*).

Os outros 4 modos (P, O, T, S) sao particularmente relevantes para **estudos longitudinais N=1** como este, porque permitem fatorar o tempo de formas que R/Q sozinhos nao capturam.

---

## 3. Aplicacao concreta ao dataset

Mapeamento dos 6 modos aos dados disponiveis:

| Modo | Aplicacao concreta no dataset | O que revela |
|---|---|---|
| **R** | ACM / MDS / cluster dos **152 topics** — quais coocorrem, como se organizam no espaco semantico | Estrutura do universo intelectual do pesquisador (espelho produtivo — ver secao 5) |
| **Q** | Cluster / ACM das **12 fontes** por perfil de topics | Uso especializado vs. fungivel das plataformas (mais janela — affordances reais diferentes) |
| **P** | MDS dos topics em **periodos** (2023, 2024, 2025, 2026) — como o espaco muda | Evolucao intelectual documentada (autoetnografia quantitizada) |
| **O** | Trajetoria de cada plataforma ao longo do tempo — meses como unidade | Convergencia (usa tudo pra tudo) ou divergencia (cada uma especializa) |
| **T** | Agrupamento de **meses** por perfil de topics | Ciclos, sazonalidade intelectual, periodos de hiperfoco |
| **S** | Snapshot em um mes especifico — o que diferencia plataformas agora | Topics exclusivos vs. compartilhados por plataforma num momento |

### 3.1 Limitacao estrutural — N=1

Cattell originalmente desenhou os modos para estudos com N multiplo. Com N=1 (um unico sujeito), os modos **R, Q, T** precisam de adaptacao:

- **R-mode** funciona sem problema (topics como variaveis, conversas como unidades de observacao, N real = 3.699 conversas — 3.067 se filtrar pelas convs com entity_hierarchy preenchido).
- **Q-mode** funciona se "pessoas" for reinterpretado como **plataformas** (N = 12 fontes). E exatamente o que Knorr-Cetina chama de "deslocamento da unidade de analise" — transpor o modo pra objetos que compartilham a mesma estrutura de dado.
- **T-mode** e limitado — exige multiplas pessoas se mover juntas no tempo, o que nao se aplica. Adaptado: multiplas **plataformas** se movem juntas no tempo.

P, O, S operam naturalmente em N=1.

---

## 4. Tecnicas estatisticas × modos

Cada modo e ortogonal a **qual tecnica se usa**. O cruzamento produz uma matriz de celulas, cada uma com pressupostos diferentes, violacoes diferentes, e gradiente espelho/janela diferente.

O desenvolvimento celula a celula esta em `EPISTEMOLOGICAL-TAXONOMY.md` (GT Mixed Analysis). Resumo das sete tecnicas principais:

| Tecnica | Origem | Tradicao | Robustez frente a dados categorizados por humanos |
|---|---|---|---|
| **ACM** | Benzécri 1960s | Escola francesa — anti-pressupostos distribucionais | Mais robusta — Benzécri recusava pressupostos desde o inicio. Biplot mostra R e Q simultaneos |
| **Chi-quadrado** | Pearson 1900 | Inferencia classica | Mais sofre — depende de independencia que nao existe quando um humano categorizou |
| **Cluster** | Sokal & Sneath 1963 | Taxonomia biologica | Intermediario — classificacao robusta mas validacao (silhouette) assume independencia |
| **MDS** | Torgerson 1952, Shepard 1962 | Psicofisica | Robusto — opera sobre distancias/similaridades, nao sobre frequencias |
| **Sequential/Lag** | Bakeman & Gottman 1997 | Etologia | Mais perto do contexto — desenhado pra observacao comportamental. Ambiguidade narrativa vs. ordem de leitura |
| **Decision tree (CHAID)** | Kass 1980 | Marketing/segmentacao | Q-mode mais janela — variavel externa preditiva produz achado sobre o fenomeno |
| **Frequencia descritiva** | — | Contagem basica | Violacao mais sutil — contagens brutas nao sao comparaveis entre registros de tamanhos diferentes |

Para **cada celula** (modo × tecnica), o pesquisador que sabe qual gradiente espelho/janela esta operando pode interpretar o output com consciencia epistemologica — em vez de tratar tudo como "achado" generico.

---

## 5. Espelho/janela como posicao epistemica

### 5.1 A distincao

Desenvolvida em `CONCEPTUAL-SYNTHESIS.md` como contribuicao original do projeto GT:

- **Espelho**: a analise revela como **o pesquisador** organizou os dados (padroes de codificacao, habitos, vies cognitivo)
- **Janela**: a analise revela algo sobre **o fenomeno** (estruturas que existiam antes/independente da codificacao)

O output visual e **identico**. A diferenca e epistemologica, nao visual — nao da pra saber qual e qual olhando pro grafico. Precisa de indicadores operacionais: colinearidade, inter-rater agreement, vazios no biplot.

### 5.2 A diferenca crucial neste projeto

No contexto do GT Mixed Analysis, "espelho" e frequentemente tratado como **ruido a minimizar** — o objetivo e aproximar o output da janela (estrutura do fenomeno).

Neste projeto (AI Interaction Analysis), **espelho e feature**:

- O objetivo e entender a propria trajetoria intelectual mediada por AI (secao 1.4.1 da fundamentacao)
- O que em outros contextos seria "artefato do codificador" aqui e "insight sobre o pesquisador"
- A propria decisao de inversao pragmatica (`02-categorizacao-storyline.md`, bloco 4.7 do `03-metodologia-storyline.md`) — usar labels vernaculares do pesquisador — e uma declaracao de espelho consciente

Essa inversao de status do espelho e uma adaptacao deliberada do framework. A taxonomia epistemologica original do GT trata espelho/janela como gradiente; aqui, parte do dataset e analisada *como espelho* deliberadamente (trajetoria pessoal), parte *como janela* (affordances das plataformas).

### 5.3 O que cada modo tende a produzir aqui

| Modo | Espelho/janela predominante | Racional |
|---|---|---|
| **R** (topics) | **Espelho** | Topics sao categorizacao do pesquisador sobre conversas proprias |
| **Q** (plataformas) | **Janela** | Affordances das plataformas sao independentes do pesquisador — API, limites, interfaces |
| **P** (evolucao dos topics) | **Espelho produtivo** | Como a estrutura conceitual do pesquisador evoluiu |
| **O** (ciclos temporais) | **Mixto** | Padroes de uso refletem affordances (janela) + preferencias/projetos (espelho) |
| **T** (plataformas no tempo) | **Janela** | Convergencia/divergencia das plataformas e informacao sobre o mercado |
| **S** (snapshot) | **Espelho** | O que esta em uso agora e sobre as escolhas atuais do pesquisador |

Separar explicitamente o que e espelho do que e janela, em cada analise, e contribuicao metodologica prevista.

---

## 6. Hipoteses testaveis (exemplos)

Formulacoes operacionais para analises especificas, derivadas do memory e refinadas aqui:

### 6.1 R-mode + ACM
*"GT Mixed Analysis", "Qualia Core", "Obsidian Qualia Coding" formam cluster no espaco semantico dos topics? "Sicredi" aparece geometricamente proximo de "Statistics"?*

Validaria a conexao entre o projeto teorico (GT) e a pratica (plugin) que foi identificada narrativamente na genealogia EITA → MAIN → Foundations.

### 6.2 Q-mode + Cluster
*Gemini e Qwen ficam juntas (ambas exploratorias, pouco uso cotidiano)? Claude.ai e ChatGPT separadas (usos distintos apesar de ambas serem chat de uso intenso)? Claude Code forma cluster proprio (dev tool distinto de chat)?*

Mediria especializacao das plataformas.

### 6.3 P-mode + MDS
*Os temas de 2023 (PKM, DataviewJS, design ethics inicial) vs. 2025 (mixed analysis, von Foerster, Qualia Coding) — como o espaco migra? Existe continuidade ou ruptura?*

Documentaria a evolucao intelectual quantitizada.

### 6.4 Sequential R-mode
*"Sicredi" → "GT Mixed Analysis" aparece em sequencia mais que o acaso? A genealogia narrativa seria confirmada como sequencia temporal no dado?*

Testaria a hipotese de genealogia intelectual via dado quantitizado.

### 6.5 Chi-quadrado Q-mode
*Fonte × topic_type — Claude Code tem mais "dev"? ChatGPT mais "exploring-ideas"? Claude.ai mais "research-analysis-discussions"?*

Cuidado: N real aqui e **12 fontes**, nao 3.699 conversas. Pressupostos de chi-quadrado quebram com N = 12 (e em particular Grok=6 / Kimi=9 quebram a regra de "expected count >= 5" em quase toda celula). A violacao e informacao (ver secao 5 do CONCEPTUAL-SYNTHESIS).

### 6.6 Frequencia descritiva
*Distribuicao de message_count por fonte × topic — existem perfis de profundidade diferentes?*

A violacao sutil: mensagens de Claude Code contam diferente das de Claude.ai (tool_events em uma, nao em outra). Precisa normalizacao.

---

## 7. Pre-requisitos operacionais

### 7.1 Ja cumpridos

- [x] Categorizacao completa (100% de human_ai categorizadas)
- [x] Vocabulario unificado (0 orphans em topics_vocabulary)
- [x] 4 parquets em `data/curated/` (enriched_projects, topics_vocabulary, conversation_topics, entity_hierarchy)
- [x] Dataset consolidado (`data/unified/`)

### 7.2 Pendentes antes do 04-analise

- [ ] **Decidir unidade de analise pra cada modo** (conversa? topic? mes? plataforma?). Cada modo tem default (ver secao 3), mas decisoes finais dependem da pergunta especifica.
- [ ] **Decidir corte temporal pros modos P, O, T.** Periodos trimestrais? Mensais? Baseados em "eras" narrativas (ver `00-genese-storyline.md`)?
- [ ] **Normalizacao de message_count entre fontes.** Claude Code tem tool events que inflacionam; clippings Obsidian nao tem tool events. Decidir criterio de peso.
- [ ] **Filtros padrao.** Sempre filtrar `interaction_type = 'human_ai'`? Sempre filtrar titulos que comecem com `[orphan parent`? Documentar como default.

### 7.3 Nao bloqueantes mas desejaveis

- [ ] Incorporar topics_vocabulary como `topic_type` de primeira classe no unified (atualmente e coluna de lookup)
- [ ] Persistir `period` (trimestre, mes) como coluna derivada pra acelerar queries temporais

---

## 8. Conexao com projeto Mixed Methods

Este framework **nao foi desenvolvido para este projeto**. Veio do projeto GT Mixed Analysis (projeto irmao, presente como `project_group` dentro deste dataset com 117 conversas). Aplicar o framework de volta a este dataset e:

1. **Validacao empirica** — testar se a taxonomia epistemologica funciona em dataset real (alem dos casos Sicredi e Qualia Coding onde foi originalmente pensada)
2. **Mise en abyme** — o corpus que produziu o framework sendo analisado pelo framework. Pesquisa sobre pesquisa sobre pesquisa (ver secao 6.7 do `03-metodologia-storyline.md`)
3. **Contribuicao metodologica** — se funcionar, demonstra que a taxonomia nao e exclusiva de QDA classico, mas aplicavel a qualquer dataset categorizado por humano

A ultima branch aberta do `CONCEPTUAL-SYNTHESIS.md` propoe:

> *"Meta-analise do JMMR como validacao empirica: o corpus de 346 artigos do JMMR (1997-2024, Onwuegbuzie 2025: 55 mencionam quantitizing) poderia ser codificado com a taxonomia epistemologica como codebook. [...] Mixed analysis sobre mixed analysis — mise en abyme como metodo"*.

Este projeto e **a primeira aplicacao** dessa validacao empirica, com um dataset alternativo (arquivo pessoal de interacao humano-AI em vez de corpus academico).

---

## 9. Referencias

### 9.1 Fundacionais

- **Cattell, R. B.** (1952). *Factor Analysis: An Introduction and Manual for the Psychologist and Social Scientist*. Harper. — Formaliza os 6 modos de fatoracao.
- **Stephenson, W.** (1935-1953). *Q Methodology*. — Inversao da unidade de analise como paradigma (fatorar pessoas, nao variaveis). Psicologia subjetiva.
- **Benzécri, J.-P.** (1960s-70s). *L'analyse des donnees*. — ACM com biplot, R e Q simultaneos. Anti-pressupostos: *"le modele doit suivre les donnees, non l'inverse"*.
- **Péladeau, N.** (2021). "Chapter 5: Mixed Analysis — R-mode and Q-mode" in *Routledge Reviewer's Guide to Mixed Methods Analysis* (Onwuegbuzie & Johnson, eds). — Primeira aparicao formal de R-mode/Q-mode na literatura de mixed methods.

### 9.2 Teoricos da costura

- **von Foerster, H.** (1984/2003). *Understanding Understanding*. Springer. — Cibernetica de segunda ordem, *"nao vemos que nao vemos"*.
- **Latour, B.** (1986). *Visualization and Cognition: Drawing Things Together*. — Inscricoes em cascata, moveis imutaveis.
- **Knorr-Cetina, K.** (2001). *Objectual Practice*. — Objetos epistemicos, *"lack of completeness of being"*.

### 9.3 Internos ao projeto (externos ao AI Interaction Analysis)

- `~/Desktop/local-workbench/My PROJECTS/Mixed methods/2025-05-27 Mixed Methods - Data Transformation/CONCEPTUAL-SYNTHESIS.md` (329 linhas)
- `~/Desktop/local-workbench/My PROJECTS/Mixed methods/2025-05-27 Mixed Methods - Data Transformation/EPISTEMOLOGICAL-TAXONOMY.md` (351 linhas)

### 9.4 Internos ao projeto (AI Interaction Analysis)

- `docs/research/fundamentacao-teorica.md` (secoes 1.4 e 4.2)
- `docs/research/metodologia-categorizacao-granularidade-assimetrica.md`
- `notebooks/main/02-categorizacao-storyline.md`
- `notebooks/main/03-metodologia-storyline.md` (secoes 4 e 5)

---

*Doc criado em 14/abr/2026 como execucao do callout 6.2 do `03-metodologia-storyline.md`.*
