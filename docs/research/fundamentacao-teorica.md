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

### 1.4 Autoethnografia

Metodo qualitativo onde o pesquisador estuda sua propria experiencia para explorar um fenomeno cultural ou social mais amplo. Combina autobiografia e etnografia, usando narrativas pessoais para refletir sobre fenomenos culturais. Requer reflexao sistematica e rigorosa (reflexive introspection).

Autoethnografias sao particularmente adequadas para estudos longitudinais de tecnologia, pois permitem tracar a evolucao do uso e seu impacto ao longo de periodos estendidos.

**Pergunta de pesquisa na autoethnografia:** nao exige hipotese formal, mas uma pergunta-guia exploratoria e recomendada para manter foco. A pergunta pode — e costuma — mudar durante o processo. Uma boa pergunta autoetnografica conecta a experiencia pessoal a um fenomeno mais amplo.

Referencias:
- [Autoethnography (Simply Psychology)](https://www.simplypsychology.org/autoethnography.html)
- [Autoethnography in HCI: Theory and Practice (Cunningham & Jones, 2005)](https://www.researchgate.net/publication/326012173_Autoethnography_in_Human-Computer_Interaction_Theory_and_Practice)
- [Autoethnographies in HCI — Literature Review (CHI 2024)](https://dl.acm.org/doi/10.1145/3613904.3642355)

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

## 4. Posicionamento deste Projeto

### 4.1 Contribuicao

| Dimensao | Literatura existente | Este projeto |
|---|---|---|
| **Design** | Experimental, controlado | Naturalistico, organico |
| **Duracao** | 3-4 semanas | ~2 anos (2024-2026, possivelmente dados de 2023) |
| **Plataformas** | Uma | Multiplas (Claude.ai, ChatGPT, Qwen, Claude Code) |
| **Metodo** | Quantitativo (surveys) | Misto (data science + autoethnografia) |
| **Participantes** | Dezenas/centenas | N=1 (profundidade sobre amplitude) |
| **Dados** | Coletados pro estudo | Pre-existentes (uso real espontaneo) |
| **Tipo de interacao** | Chat apenas | Chat + ferramenta de desenvolvimento (Claude Code) |

### 4.2 Perguntas-Guia Exploratorias (candidatas)

1. *"Como minha relacao com assistentes de AI evoluiu ao longo de ~2 anos de uso, e o que isso revela sobre adaptacao humana a agentes conversacionais?"*
2. *"De que formas meu estilo de comunicacao, escolha de ferramenta e nivel de confianca mudaram ao longo do tempo?"*
3. *"Como a transicao de chat (Claude.ai) para ferramenta de trabalho (Claude Code) transformou a natureza da interacao?"*

A pergunta definitiva deve emergir do EDA — os dados revelam o que vale perguntar.
