# Fundamentacao Teorica — AI Interaction Analysis

## 1. Design do Estudo

### 1.1 Estudo Longitudinal

Acompanha os mesmos sujeitos ao longo do tempo, com coleta de dados em multiplos pontos temporais. Permite observar mudanca, evolucao e relacoes de causalidade. Nao exige grandes amostras — estudos qualitativos longitudinais podem incluir poucos participantes ou ate um unico sujeito (N=1).

Referencia: [Longitudinal studies (Caruana et al., 2015 - PMC)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4669300/)

### 1.2 Estudo Transversal (Cross-Sectional)

Coleta dados de uma populacao num unico ponto no tempo. Compara grupos ou categorias naquele recorte. Mais rapido, mas nao captura dinamica de mudanca.

Referencia: [Overview: Cross-Sectional Studies (Wang & Cheng, 2020 - PMC)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9536510/)

### 1.3 Design Misto

Este projeto combina ambos: o eixo temporal (longitudinal — evolucao ao longo de ~2 anos) e recortes comparativos entre plataformas (transversal — Claude vs ChatGPT vs Qwen num dado periodo). Na literatura metodologica, isso e referido como **mixed-design** ou design longitudinal com comparacoes transversais.

### 1.4 Autoethnografia e seus desdobramentos

Este projeto nao opera em um unico tipo de autoetnografia. Quatro tradicoes se sobrepoem simultaneamente, cada uma capturando uma dimensao diferente do mesmo fenomeno. As quatro nao sao alternativas — sao camadas.

#### 1.4.1 Autoethnography classica

Metodo qualitativo onde o pesquisador estuda sua propria experiencia para explorar um fenomeno cultural ou social mais amplo. Combina autobiografia e etnografia, usando narrativas pessoais para refletir sobre fenomenos culturais. Requer reflexao sistematica e rigorosa (reflexive introspection).

Autoethnografias sao particularmente adequadas para estudos longitudinais de tecnologia, pois permitem tracar a evolucao do uso e seu impacto ao longo de periodos estendidos.

**Pergunta de pesquisa na autoethnografia:** nao exige hipotese formal, mas uma pergunta-guia exploratoria e recomendada para manter foco. A pergunta pode — e costuma — mudar durante o processo. Uma boa pergunta autoetnografica conecta a experiencia pessoal a um fenomeno mais amplo.

Aplicacao aqui: a trajetoria do pesquisador (designer → pesquisador mixed methods → construtor de ferramenta QDA) e dado. Os ~192k mensagens distribuidas em ~3.3 anos sao registro dessa trajetoria mediada por AI.

Referencias:
- [Autoethnography (Simply Psychology)](https://www.simplypsychology.org/autoethnography.html)
- [Autoethnography in HCI: Theory and Practice (Cunningham & Jones, 2005)](https://www.researchgate.net/publication/326012173_Autoethnography_in_Human-Computer_Interaction_Theory_and_Practice)
- [Autoethnographies in HCI — Literature Review (CHI 2024)](https://dl.acm.org/doi/10.1145/3613904.3642355)

#### 1.4.2 Autobiographical Design (Neustaedter & Sengers, 2012)

Posicao do pesquisador como designer-usuario do proprio sistema em investigacao. Nao e avaliar tecnologia de terceiros — e construir, usar de verdade em contexto real, e gerar conhecimento a partir dessa dupla posicao.

Aplicacao aqui: o **Qualia Coding**, plugin de analise qualitativa construido pelo pesquisador no Obsidian, e usado em pesquisa de UX profissional real (casos Sicredi, Estapar, Dasa). O plugin nao e artefato teorico — e trabalho que deu conta de projetos que pagaram conta. A posicao autobiographical design esta no fato de que o codigo do plugin e o uso dele sao produzidos pela mesma pessoa, em ciclo iterativo contaminado (o que o plugin precisa fazer e definido por quem o constroi usando).

Referencia: [Autobiographical Design in HCI Research: Designing and Learning through Use-It-Yourself (Neustaedter & Sengers, 2012)](https://dl.acm.org/doi/10.1145/2317956.2318034)

#### 1.4.3 Autotechnography (Gaver & Gaver, 2023)

A tecnologia nao e ferramenta neutra usada pelo pesquisador — ela co-produz o conhecimento que o pesquisador acha que esta produzindo sozinho. Autotechnography reconhece explicitamente que as decisoes intelectuais tomadas durante pesquisa autoetnografica com tecnologia sao decisoes *coletivas* entre pesquisador e tecnologia, mesmo quando parecem individuais.

Aplicacao aqui: as IAs (Claude.ai, ChatGPT, Qwen, Gemini, Perplexity, NotebookLM, Claude Code, Codex, Gemini CLI) moldaram o caminho intelectual documentado no corpus. O corpus categorizado em `02-categorizacao-storyline.md` documenta projetos cujas direcoes de pesquisa, taxonomias e artefatos foram co-produzidos em interacao com essas ferramentas. A distincao "o que eu pensei" vs "o que a AI sugeriu" e operacionalmente indistinguivel em muitos pontos — e essa indistincao e o dado autotechnografico.

Referencia: [What Should We Expect from Research through Design? It depends on how it's done (Gaver, Krogh, Boucher & Chatting, 2022)](https://dl.acm.org/doi/10.1145/3491102.3501791) e trabalhos relacionados dos Gavers sobre research through design.

#### 1.4.4 Meta-autoetnografia

O termo aparece em uso recente na literatura com sentido especifico: meta-autoethnography como revisao co-construtiva descritiva e narrativa de multiplas publicacoes de multiplos autores, em "scoping review" reflexivo ([ScienceDirect 2025](https://www.sciencedirect.com/science/article/abs/pii/S0147176725000070)).

Neste projeto, o termo e **adaptado** pra uma aplicacao adjacente mas distinta: *usar AI pra reconstruir como se usou AI pra construir conhecimento*. A reconstrucao narrativa dos 4 storylines canonicos (`notebooks/main/00-genese-storyline.md`, `01-padronizacao-storyline.md`, `02-categorizacao-storyline.md`, `03-metodologia-storyline.md`) e o artefato concreto dessa operacao — narrativa autoetnografica em primeira pessoa, produzida via o mesmo dataset que o metodo estuda, em co-ativacao humano-AI registrada no proprio corpus.

A operacao e recursiva: cada storyline foi escrito consultando o dataset (DuckDB queries, git log, memory), identificando citacoes literais do pesquisador em sessoes anteriores, e tecendo narrativa que inclui essas citacoes como evidencia. O dataset que documenta o uso de AI foi material pra reconstruir esse uso via AI — turtles all the way down.

Referencia: [Meta-autoethnography as a co-constructive descriptive and narrative methodology (ScienceDirect 2025)](https://www.sciencedirect.com/science/article/abs/pii/S0147176725000070) — uso adaptado.

#### 1.4.5 Sobreposicao — quatro camadas do mesmo fenomeno

As quatro tradicoes operam simultaneamente, nao sucessivamente:

- **Autoethnography classica** — trajetoria pessoal como dado
- **Autobiographical design** — Qualia Coding construido e usado pelo pesquisador
- **Autotechnography** — IAs co-produzindo o caminho intelectual documentado no corpus
- **Meta-autoetnografia** — AI reconstruindo como AI foi usada, via o proprio corpus

Os tres fios identificados no Project Archaeologist (plugin, profissional, teorico) sao tres camadas do mesmo fenomeno, nao projetos separados. O Foundations.md e exploracao teorica, o Qualia Coding e exploracao pratica, ambos sao dados da autoetnografia — e ambos foram produzidos em co-ativacao com as ferramentas documentadas no corpus.

O review de Kaltenhauser, Stefanidi & Schoning (CHI 2024, 31 papers) nao cobre essa sobreposicao de 4 camadas com dados cross-plataforma recuperados programaticamente. E onde a contribuicao original do projeto se localiza: nao e "mais uma autoetnografia de uso de AI", e autoetnografia em 4 camadas com dataset reconstruido pra estudar sua propria producao.

### 1.5 Personal Informatics / Quantified Self

Pratica de explorar questoes pessoais conduzindo estudos N-of-1 com abordagem empirica estruturada. Li, Dey & Forlizzi (2010) propuseram um modelo de 5 estagios: preparation, collection, integration, reflection, action.

Referencia: [A Stage-Based Model of Personal Informatics Systems (Li, Dey & Forlizzi, 2010)](https://quantifiedself.com/blog/a-stage-based-model-of-personal-informatics-systems/)

---

## 2. Conversation Analysis (CA)

### 2.1 Origens

Desenvolvida no final dos anos 1960 e inicio dos 1970 pelo sociologo Harvey Sacks e seus colaboradores Emanuel Schegloff e Gail Jefferson, na UCLA. Influenciada pela etnometodologia de Harold Garfinkel e pela concepcao de ordem interacional de Erving Goffman.

### 2.2 Obras Seminais

- **Sacks, Schegloff & Jefferson (1974)** — *"A Simplest Systematics for the Organization of Turn-Taking for Conversation"*. Paper fundacional da CA. 20.000+ citacoes. Estabeleceu a "economia de turnos" como caracteristica organizacional basica da conversa.
- **Schegloff & Sacks (1973)** — *"Opening Up Closings"*. Como conversas terminam. Primeira discussao de sequence organization e adjacency pairs.
- **Schegloff, Jefferson & Sacks (1977)** — *"The Preference for Self-Correction in the Organization of Repair in Conversation"*. Estudo fundacional sobre mecanismos de reparo.

### 2.3 Conceitos-Chave

| Conceito | Definicao |
|---|---|
| **Turn-taking** | Sistema de quem fala quando. Peca central da CA. Governado por regras de alocacao e transicao. |
| **Adjacency pairs** | Pares de acoes sequencialmente ligadas: pergunta-resposta, cumprimento-cumprimento, pedido-aceitacao/recusa. |
| **Repair** | Mecanismos de correcao na conversa. Auto-correcao (self-repair) e preferida sobre hetero-correcao (other-repair). |
| **Sequence organization** | Como acoes conversacionais se organizam em sequencias maiores (pre-sequencias, insercoes, pos-expansoes). |

### 2.4 CA Aplicada a Interacao com AI

A aplicacao de CA a chatbots e LLMs e um campo emergente que desafia conceitos classicos como "intersubjetividade" e "socialidade" quando aplicados a maquinas. Estudos mostram padroes distintos em interacao humano-chatbot vs humano-humano: humanos se autodivulgam mais intimamente com chatbots, e chatbots fazem mais perguntas reciprocas.

Referencias:
- [Conversation Analysis - Wikipedia](https://en.wikipedia.org/wiki/Conversation_analysis)
- [CA and Conversational AI Engineers - ISCA](https://www.conversationanalysis.org/8703-2/)
- [Human-Chatbot Conversations Comparison (Hill et al., 2015)](https://www.sciencedirect.com/science/article/abs/pii/S0747563215001247)

---

## 3. Human-AI Interaction (HAI)

### 3.1 Pesquisadores-Chave

- **Meredith Ringel Morris** — Diretora e Principal Scientist de Human-AI Interaction no Google DeepMind. 34.000+ citacoes. Pesquisa em antropomorfismo de LLMs, acessibilidade, Human-Centered AI.
- **Q. Vera Liao** — University of Michigan. 14.800+ citacoes. Especialista em explainable AI, conversational agents, AI transparency. Paper relevante: *"AI Transparency in the Age of LLMs: A Human-Centered Research Roadmap"* (2023).
- **Saleema Amershi** (Microsoft Research) — Co-autora de *"Guidelines for Human-AI Interaction"* (CHI 2019), 18 guidelines de design para interacao com AI.

### 3.2 Conceitos-Chave

| Conceito | Definicao |
|---|---|
| **User adaptation** | Como usuarios modificam comportamento, expectativas, linguagem e estrategias ao interagir com AI ao longo do tempo. |
| **Mental models** | Representacoes internas de como o sistema AI funciona — o que pode fazer, por que produz certos outputs, como controla-lo. Conceito originario de Donald Norman (1983). |
| **Prompt refinement** | Evolucao iterativa na formulacao de pedidos a LLMs, tanto dentro de uma sessao quanto ao longo do tempo. Ver: Zamfirescu-Pereira et al. (CHI 2023) — *"Why Johnny Can't Prompt"*. |
| **Self-disclosure** | Pessoas tendem a se revelar mais intimamente com chatbots do que com humanos em interacoes similares. |
| **Antropomorfismo** | Tendencia de atribuir caracteristicas humanas a AI. Area ativa de pesquisa de Morris (Google DeepMind). |

### 3.3 Estudos Longitudinais Recentes

| Estudo | Duracao | N | Foco |
|---|---|---|---|
| MIT Media Lab (2025) | 4 semanas | 981 | Efeitos psicossociais de uso de chatbot. Participantes que usaram mais voluntariamente tiveram resultados piores (solidao, dependencia). |
| Companion Chatbot Study (2025) | 21 dias | 183 | Antropomorfismo e impacto social. |
| ChatGPT Daily Use (2024-25) | 4 semanas | ~100 | Self-disclosure e formacao de intimidade. |

**Lacuna na literatura:** todos os estudos longitudinais encontrados sao experimentais (uso instruido), curtos (3-4 semanas) e mono-plataforma. Nao ha estudos naturalisticos, de longa duracao, multi-plataforma ou N=1 com dados de uso real espontaneo.

Referencias:
- [MIT Media Lab Longitudinal Study (2025)](https://arxiv.org/abs/2503.17473)
- [Companion Chatbot Longitudinal RCT (2025)](https://arxiv.org/abs/2509.19515)
- [Human-AI Intimacy Formation](https://arxiv.org/html/2505.24658)
- [Meredith Ringel Morris - Google Research](https://research.google/people/meredithringelmorris/)
- [Q. Vera Liao - Google Scholar](https://scholar.google.com/citations?user=bbe_MZEAAAAJ&hl=en)

### 3.4 Autoethnografia Aplicada a AI (2024-2025)

Pesquisadores ja estao usando autoethnografia para estudar interacao com LLMs:

- **Wang (2025)** — *"AI for social science: A sociology PhD candidate's autoethnography on how LLMs are changing research work"*. Doutoranda estudou como LLMs mudaram seu proprio trabalho de pesquisa.
- **Panke (2025)** — *"How Can (A)I Research This? An Autoethnographic Exploration of Generative AI in Research, Teaching and Instructional Design"*.
- **Collaborative autoethnography com chatbots sociais (HAI 2024)** — 10 dias de interacao com chatbot da Meta. Identificaram 5 estagios de relacionamento: Playing Around - Infatuation - Committing - Frustration - Enlightenment/Readjustment.
- **GenAI and me (2024)** — Estudo autoetnografico sobre a construcao de uma "partnership aumentativa" com GenAI, usando lente relacional.

Referencias:
- [Wang (2025) - AI Magazine](https://onlinelibrary.wiley.com/doi/10.1002/aaai.70046?af=R)
- [Panke (2025)](https://journals.sagepub.com/doi/10.1177/00224871251325065)
- [Collaborative Autoethnography with AI Chatbots (HAI 2024)](https://dl.acm.org/doi/10.1145/3765766.3765830)
- [GenAI and me (2024)](https://link.springer.com/article/10.1007/s00779-024-01810-y)

---

## 4. Mixed Analysis como Framework Epistemico

A fundamentacao original (secoes 1-3) cobria autoetnografia, Conversation Analysis e Human-AI Interaction. Durante a execucao do projeto, uma camada teorica adicional entrou em cena via o projeto irmao **GT Mixed Analysis** (presente como `project_group` dentro deste dataset, com 117 conversas). Essa camada nao era parte do plano inicial — emergiu da aplicacao concreta e foi documentada retroativamente em 5/abr/2026.

A sintese completa esta em dois documentos externos, fisicamente localizados no projeto GT Mixed Analysis:

- `~/Desktop/local-workbench/My PROJECTS/Mixed methods/2025-05-27 Mixed Methods - Data Transformation/CONCEPTUAL-SYNTHESIS.md` (329 linhas)
- `~/Desktop/local-workbench/My PROJECTS/Mixed methods/2025-05-27 Mixed Methods - Data Transformation/EPISTEMOLOGICAL-TAXONOMY.md` (351 linhas)

Esta secao destila o essencial relevante para posicionar **este** projeto. Detalhes operacionais do framework estao em `docs/research/framework-analitico.md`.

### 4.1 Os quatro teoricos da costura

| Teorico | Contribuicao | Aplicacao ao projeto |
|---|---|---|
| **Heinz von Foerster** (cibernetica de 2a ordem) | Observacao de 2a ordem: o observador e parte do sistema observado. *"Nao vemos que nao vemos"* — toda observacao tem pontos cegos. | R-analysis = observacao de 2a ordem (espelho); Q-analysis = retorno a 1a ordem (janela). O ciclo R→Q→recodificacao calibra assintoticamente. |
| **Bruno Latour** (inscricoes em cascata) | Cada transformacao dos dados (fala → transcricao → codigo → matriz → mapa) e uma traducao; moveis imutaveis circulam preservando algumas propriedades e perdendo outras. | Quantitizar = subir a cadeia (codigos viram matriz viram geometria); qualitizar = descer (interpretar clusters, voltar aos originais). |
| **Karin Knorr-Cetina** (objetos epistemicos) | Objetos epistemicos sao sempre em processo, geram perguntas em vez de respostas, tem *"lack of completeness of being"*. | Codigos qualitativos sao objetos epistemicos — nunca fecham. O loop R↔Q e recurso, nao defeito. |
| **Normand Péladeau** (R-mode/Q-mode) | Primeira aparicao formal de R-mode (clustering de variaveis) e Q-mode (clustering de casos) na literatura de mixed methods (2021, Routledge). Terminologia vem de quem constroi ferramentas QDA. | Nomes formais pra operacao proposta intuitivamente — alternar unidade de analise entre codigos e participantes/plataformas. |

Referencias:
- von Foerster, H. (2003). *Understanding Understanding*. Springer.
- Latour, B. (1986). *Visualization and Cognition: Drawing Things Together*.
- Knorr-Cetina, K. (2001). *Objectual Practice*.
- Péladeau, N. (2021). Chapter 5 in *Routledge Reviewer's Guide to Mixed Methods Analysis*.

### 4.2 A distincao espelho/janela

Contribuicao original do projeto GT (nao encontrada na literatura varrida, 20 referencias documentadas): quando R-analysis e aplicada sobre codigos qualitativos, o output pode ser duas coisas:

- **Espelho** — revela como o pesquisador organizou os dados (padrao de codificacao, habitos cognitivos)
- **Janela** — revela estrutura do fenomeno que existia antes da codificacao

O output visual e identico — a diferenca e epistemologica, nao visual. Nao da pra saber qual e qual olhando pro grafico.

Isso tem implicacao direta pra **este** projeto. Como autoetnografia, a posicao invertida: em vez de minimizar espelho pra aproximar-se da janela, **espelho e feature** — o objetivo e entender como o pesquisador organiza o proprio arquivo. Detalhes em `framework-analitico.md` (secao 5).

### 4.3 Violacao dos pressupostos como informacao epistemologica

Posicao articulada em `CONCEPTUAL-SYNTHESIS.md`:

> *"Quando ferramentas estatisticas multivariadas (ACM, MDS, cluster) sao aplicadas sobre output de codificacao qualitativa, os pressupostos sao sistematicamente violados — e essa violacao nao e defeito metodologico, e informacao epistemologica."*

Os pressupostos classicos da inferencia estatistica (independencia das observacoes, homogeneidade das categorias, N suficiente, estabilidade dos dados) quebram estruturalmente em bases categorizadas por humanos. A literatura de mixed methods trata isso como **problema tecnico a resolver** (binarizar, ajustar medida de similaridade, aumentar N). A proposta aqui e que a violacao revela algo sobre a relacao observador-observado, e deve ser **lida** em vez de eliminada.

### 4.4 Cinco camadas de natureza distinta no pipeline

Na retrospectiva de 10/abr/2026 (`metodologia-categorizacao-granularidade-assimetrica.md`), ficou explicito que o que parecia ser um pipeline linear sao **camadas de natureza distinta**, com criterios de reprodutibilidade diferentes:

| # | Camada | O que faz | Reprodutibilidade |
|---|---|---|---|
| 1 | **Parsing e merge** | Transformacao estrutural de raw JSON pra parquet padronizado | Reprodutivel mecanicamente |
| 2 | **Profiling** | Diagnostico de cobertura dos campos — nao produz dados novos | Reprodutivel com os mesmos insumos |
| 3 | **Imputation** | Preenchimento de campos faltantes via lookup/inferencia (title, model, account, mode) | Reprodutivel com os mesmos insumos |
| 4 | **Enrichment** | Criacao de dimensoes novas que nao existiam nos dados originais (project_group, topics) | **Nao reprodutivel** — depende de julgamento humano, contexto profissional, memoria episodica |
| 5 | **Categorizacao/taxonomia** | Esquema de classificacao com hierarquia de 4 niveis e modos assimetricos | **Nao reprodutivel** — cada entry de override e decisao qualitativa |

Implicacao metodologica direta:

> *"Parsing e reprodutivel mecanicamente: rode o script, sai o mesmo resultado. Imputation e reprodutivel com os mesmos insumos. Enrichment e categorizacao nao sao reprodutiveis no sentido tecnico — dependem de julgamento humano, contexto profissional, memoria episodica. Se outro pesquisador aplicasse o mesmo processo ao mesmo corpus, os PGs e as entidades seriam diferentes. Isso nao e falha — e a natureza de pesquisa qualitativa."*

Essa distincao e central pra posicionar este projeto na literatura:

- Camadas 1-3 sao engenharia de dados — respondem a padroes de qualidade tecnica (idempotencia, integridade referencial, testes).
- Camadas 4-5 sao **pesquisa qualitativa quantitizada** — respondem a padroes de pesquisa qualitativa (transparencia de decisoes, rastreabilidade, reflexao sobre o processo de codificacao).

Debates relevantes pra onde isso se encaixa:
- Reprodutibilidade em pesquisa qualitativa (literatura recente questiona se e criterio aplicavel)
- Valor de julgamento humano vs. algoritmico (autoetnografia aceita explicitamente o humano como instrumento de medida)
- Papel da documentacao de decisoes (literate programming, notebooks Quarto — ver `03-metodologia-storyline.md` bloco 3)

### 4.5 Referencias adicionais

- Péladeau, N. (2021). "Chapter 5: Mixed Analysis — R-mode and Q-mode" in *Routledge Reviewer's Guide to Mixed Methods Analysis* (Onwuegbuzie & Johnson, eds).
- Cattell, R. B. (1952). *Factor Analysis: An Introduction and Manual for the Psychologist and Social Scientist*. Harper.
- Stephenson, W. (1953). *The Study of Behavior: Q-technique and its Methodology*. University of Chicago Press.
- Benzécri, J.-P. (1973). *L'analyse des donnees: Tome II — L'analyse des correspondances*. Dunod.

---

## 5. Posicionamento deste Projeto

### 5.1 Contribuicao

| Dimensao | Literatura existente | Este projeto |
|---|---|---|
| **Design** | Experimental, controlado | Naturalistico, organico |
| **Duracao** | 3-4 semanas | ~3.3 anos (dez/2022 — mar/2026) |
| **Plataformas** | Uma | 13 fontes (7 web + 3 CLI + 3 manual saves) |
| **Metodo** | Quantitativo (surveys) | Misto (data science + autoethnografia) |
| **Participantes** | Dezenas/centenas | N=1 (profundidade sobre amplitude) |
| **Dados** | Coletados pro estudo | Pre-existentes (uso real espontaneo) |
| **Tipo de interacao** | Chat apenas | Chat + ferramenta de desenvolvimento (Claude Code) |

### 5.2 Perguntas-Guia

O projeto opera com **duas perguntas-guia complementares** — uma sobre o fenômeno, outra sobre o método. As duas se sustentam mutuamente.

#### Pergunta A — fenômeno

> *"Como a interacao humano-AI multi-plataforma ao longo de ~3.3 anos co-produziu uma trajetoria intelectual N=1 (de designer a pesquisador mixed methods, passando por construtor de ferramenta QDA), e que padroes emergem de um dataset naturalistico reconstruido programaticamente?"*

Essa e a investigacao empirica — o que o corpus revela sobre a trajetoria documentada.

#### Pergunta B — metodo

> *"Como a sobreposicao de 4 camadas autoetnograficas (classica, autobiographical design, autotechnography, meta-autoetnografia) opera num projeto com dataset cross-plataforma, e que contribuicao metodologica essa sobreposicao oferece a estudos longitudinais de interacao humano-AI?"*

Essa e a reflexao metodologica — o que o processo de conduzir o projeto revela sobre como esse tipo de pesquisa pode ser feita.

#### Relacao entre as duas

O review de Kaltenhauser, Stefanidi & Schoning (CHI 2024, 31 papers) cobre questoes proximas a **A**, mas nao a **B**. A contribuicao principal do projeto se localiza em **B** — porque **A** so se torna possivel com o metodo que **B** descreve.

Isso e coerente com a posicao da autoetnografia classica (secao 1.4.1): a pergunta-guia pode mudar durante o processo, e a reconstrucao narrativa dos 4 storylines canonicos (`notebooks/main/`) foi o que permitiu refinar essas formulacoes a partir das tres candidatas originais (ver historico abaixo).

#### Historico — perguntas-guia originais (26/mar/2026, madrugada)

As tres perguntas originais, escritas durante a sessao de gravacao da fundamentacao antes mesmo do pipeline existir:

1. *"Como minha relacao com assistentes de AI evoluiu ao longo de ~3 anos de uso, e o que isso revela sobre adaptacao humana a agentes conversacionais?"*
2. *"De que formas meu estilo de comunicacao, escolha de ferramenta e nivel de confianca mudaram ao longo do tempo?"*
3. *"Como a transicao de chat (Claude.ai) para ferramenta de trabalho (Claude Code) transformou a natureza da interacao?"*

Essas foram colocadas como candidatas com a nota: *"A pergunta definitiva deve emergir do EDA — os dados revelam o que vale perguntar"*.

O que aconteceu 19 dias depois: o metodo de reconstrucao (a serie canonica 00-03 em 1a pessoa) mostrou que a #1 era reducionista (captava so "adaptacao humana" — perdia autotechnography), a #3 virou um *achado* narrativo do 00 (a transicao chat → CLI e parte da historia, nao a pergunta), e a #2 era refinamento de #1 — podiam fundir. Por outro lado, emergiram dimensoes que nao estavam em nenhuma das tres: os 4 metodos autoetnograficos sobrepostos, a genealogia intelectual (EITA → MAIN → Foundations → Qualia Coding → GT Mixed Analysis), a posicao "espelho e feature" em autoetnografia de AI, e a dimensao meta-autoetnografica.

A formulacao atual (A + B) reflete o estado do projeto em 14/abr/2026. Provavelmente vai ser refinada novamente.
