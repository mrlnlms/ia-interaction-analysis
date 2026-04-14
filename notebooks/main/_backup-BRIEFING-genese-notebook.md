# Briefing — Notebook "Gênese do Projeto"

**Objetivo:** criar um notebook Quarto (.qmd) que conte a história de como o projeto AI Interaction Analysis nasceu. Deve funcionar como mapa de evidências com dados ao vivo do dataset E como narrativa envolvente. O notebook atual (00-genese.qmd) ficou seco — tabelas sem alma. A versão restaurada do 01 (01-coleta-e-extracao.qmd) tem um storytelling melhor mas mistura gênese com coleta técnica. Preciso de um 00 que seja tão bom quanto as melhores partes do 01 mas focado na gênese.

---

## O que é o projeto

Estudo longitudinal N=1 de interação humano-AI. Uma pessoa (Marlon, Senior UX/CX Researcher e data scientist), ~5.000 conversas, 13 plataformas, dez/2022 a mar/2026. Pipeline Python + DuckDB + Quarto no Positron. Dados em parquet, queries SQL.

## O que o notebook deve cobrir

### 1. As sementes — 3 gestos recorrentes ANTES do projeto existir

O projeto formalmente começa em 26/mar/2026 (primeiro commit). Mas 3 comportamentos aparecem nos dados meses antes e retroativamente viraram dados e padrões analíticos:

**Gesto 1 — Preservação (mai/2025 →)**
- 21 clippings Obsidian salvos manualmente (mai-nov/2025) — 18 são ChatGPT no gap da extensão Chrome
- 5 copypastes de chats web (dez/2025) — episódio de comparative prompting com 4 AIs
- 3 sessões terminal Claude Code (fev/2026) — JSONL original perdido
- Na época: "não quero perder isso". Retroativamente: Manual Saves do pipeline.

**Gesto 2 — Auto-representação (nov/2025 →)**
- nov/2025: "Mapeando meu perfil cognitivo e comportamental" no Claude.ai
- jan/2026: "Te conheço pelos padrões" no ChatGPT ("Você me conhece bem?" → resposta com análise de padrões cognitivos)
- fev/2026: retoma no Claude.ai
- 8/mar/2026: backup explícito do perfil em 5 plataformas ("Me entregue TUDO que puder")
- Curiosidade: como AIs me representam? → precursora da pergunta do projeto

**Gesto 3 — Comparative prompting (dez/2025 →)**
- dez/2025: clustering WhatsApp enviado a 4 AIs (Claude, ChatGPT, Gemini ×2, Qwen)
- 25/fev/2026: post LinkedIn sobre /insights enviado a 6 plataformas pra feedback
- 8/mar/2026: mesmo prompt de backup → 5 plataformas
- Sem saber, o pesquisador repetia o gesto que viria a ser um dos 10 padrões analíticos (863 pares detectados no dataset)

**Catalisador — /insights do Claude Code (13/fev/2026)**
- Primeiro facet: sessão sobre Clube Smiles
- 471 facets gerados no total
- Mostrou que era possível olhar pro próprio histórico e extrair padrões
- Pergunta que ficou: "imagina se eu pudesse fazer pra TODAS as plataformas?"
- 25/fev: post LinkedIn articulando a ideia — "ninguém tá falando disso"

**Infraestrutura mental — WhatsApp (out-dez/2025)**
- 11 conversas sobre pipeline de análise de conversas 1-a-1
- Python + Quarto, pipeline de dados, wrangling
- Ficou no meio do caminho mas montou o repertório técnico
- Plantou: "conversa é dado analisável"

### 2. O projeto nasce — 26/mar/2026

Sessão `golden-sprouting-clock` no Claude Code. Tudo num dia: brainstorm, spec, scaffold, schema, DuckDB.

**Citações reais da sessão:**

User: *"Este será um projeto de análise da interação entre eu e inteligência artificial ao longo do tempo. Quase que um estudo, longitudinal seria correto dizer?"*

Claude Code: *"Um estudo longitudinal é exatamente o termo certo."*

User: *"O objetivo é praticar mais técnicas de data science. (...) É algo exploratório mesmo. Confesso que não conheço projetos de análise assim... tirei da minha cabeça mesmo só pelo volume de dados."*

User (sobre DuckDB): *"nunca ouvi falar... mas acho que pode ser uma boa pra treinar SQL. qual a diferença?"*

### 3. O enquadramento — co-construído em 48h

**Dia 1 (26/mar):** Na mesma sessão do scaffold, Claude Code pesquisou CA (Sacks, Schegloff, Jefferson), HAI (Morris, Liao, Amershi), designs longitudinais, mixed-methods. Compilou primeiro rascunho da fundamentação teórica. Design de pesquisa e infraestrutura técnica nasceram juntos.

**Dia 2 (27/mar):** Sessão `dazzling-napping-tiger` (CC): *"Um estudo autoetnográfico quantitativo da sua própria interação com AIs. N=1, longitudinal (~2 anos), multi-plataforma (6+ ferramentas), com ~172k mensagens. Já vi algo parecido? Não nessa escala."*

Conversa dedicada no Claude.ai ("Estudo autoetnográfico longitudinal sobre interação humano-IA", 36 msgs):
- Pesquisador trouxe os 4 pilares: Personal Informatics, Autoetnografia, Longitudinal N=1, CA
- Claude.ai: *"o que você não tem é nomenclatura formalizada. A intuição teórica já está no projeto"*
- Mapeou pra: Gênese Instrumental (Rabardel 1995), Autobiographical Design (Neustaedter & Sengers 2012), autotechnography (Wakkary/Desjardins)
- Pesquisador: *"eu tava lendo um paper de CHI que diferencia autoetnografia, autotecnografia e design autobiográfico... daria pra entrar como 3 tipos de projeto né"*
- Pesquisador: *"não tenho teoria nenhuma kk me ajuda nisso"* → Claude.ai: *"calma, você tem mais teoria do que percebe"*

**Dia 3 (28/mar):** Sessão `d086aec5` (CC, 40 menções a autoetnografia):
- Pesquisador articulou explicitamente os 3 tipos + suas definições formais
- Claude Code: *"Este projeto inteiro é simultaneamente: (1) Autobiographical Design — designer-usuário do Qualia Coding, (2) Autotechnography — AIs moldaram processo intelectual, (3) Autoethnography — trajetória pessoal é o dado, (4) meta-autoetnografia — usando AI pra reconstruir como usou AI"*
- *"Conversar com AI sobre conversar com AI sobre conversar... turtles all the way down."*
- Mesma sessão: frustração com OpenAI documentada como "ouro etnográfico"

**Sessões posteriores (abr/2026) — o enquadramento estabiliza:**
- 6/abr: ao categorizar conversas, pesquisador hesita — *"self-reflection, ou autoetnografia... a que existir já"*
- 10/abr: "arqueologia de si mesmo" durante leitura de conversas órfãs
- 10/abr: articula 5 camadas de natureza distinta (parsing, profiling, imputation, enrichment, categorização)

### 4. Posicionamento na literatura

**Lacuna (da fundamentação teórica):** "todos os estudos longitudinais de HAI encontrados são experimentais (uso instruído), curtos (3-4 semanas) e mono-plataforma. Não há estudos naturalísticos, de longa duração, multi-plataforma ou N=1 com dados de uso real espontâneo."

**Tabela de contraste:**

| Dimensão | Literatura | Este projeto |
|---|---|---|
| Design | Experimental, controlado | Naturalístico, orgânico |
| Duração | 3-4 semanas | ~3.3 anos |
| Plataformas | Uma | 13 fontes |
| Método | Quantitativo (surveys) | Misto (data science + autoetnografia) |
| Participantes | Dezenas/centenas | N=1 |
| Dados | Coletados pro estudo | Pré-existentes (uso real) |
| Interação | Chat apenas | Chat + CLI de desenvolvimento |

**Referências próximas:** Wang 2025 (PhD sociology + LLMs), Panke 2025 (GenAI in research), HAI 2024 (collaborative autoethnography com chatbot Meta, 10 dias). Nenhum com ~5.000 conversas em 13 fontes.

**Personal Informatics (Li, Dey & Forlizzi 2010):** 5 estágios — preparation, collection, integration, reflection, action. O projeto viveu exatamente essas etapas na mesma ordem.

### 5. O insight recursivo

A frase "estudo longitudinal N=1 de interação humano-AI" não existia pronta — foi co-construída em ~1 semana de diálogo entre pesquisador e múltiplas AIs.

O enquadramento teórico do estudo sobre interação humano-AI foi construído *por meio de* interação humano-AI. O objeto de estudo contém a gênese do estudo.

Na categorização (abr/2026): *"a co-ativação funcionou como memória distribuída: eu trazia memória episódica, a IA trazia memória de contexto estendido, o filesystem trazia evidência arqueológica. Nenhuma dessas três sozinha teria fechado o inventário."*

### 6. A discussão teórica mais profunda (sessão 6/abr — `bb1aa87c`)

Sessão de ~58 mensagens sobre a costura conceitual do Mixed Analysis:
- Genealogia intelectual: Sicredi → Estapar → CodeMarker → Qualia → GT Mixed Analysis
- R/Q-Analysis decomposto epistemologicamente
- Von Foerster, Latour, cibernética de segunda ordem
- Espelho/janela como metáfora epistemológica
- Violações de pressupostos estatísticos em dados qualitativos codificados (ACM, chi-quadrado)
- Onwuegbuzie framework de quantitizing
- Saldaña capítulos sobre métodos quantitativos aplicados a códigos
- Pesquisador: *"isso parece de fato novo... tipo, o r/q-analysis decomposto epistemologicamente?"*
- *"amo esse tipo de sessão"*

Docs gerados: `CONCEPTUAL-SYNTHESIS.md` e `EPISTEMOLOGICAL-TAXONOMY.md` no projeto Mixed Methods.

---

## Decisões de design (do draft v2)

1. **NÃO abrir com "estudo longitudinal N=1"** — essa frase não existia no dia 1. Aparece pela primeira vez na seção de enquadramento, onde nasce.
2. **Abertura neutra:** "Este projeto reúne ~3 anos de conversas com inteligências artificiais — uma pessoa, múltiplas plataformas, ~5.000 conversas."
3. **Usar queries ao vivo** do DuckDB pra mostrar as evidências (datas, títulos, contagens) — não só afirmar, provar.
4. **Tom:** mapa de evidências que serve de base pra escrita interpretativa do pesquisador. Narrativo mas ancorado em dados.

## O que NÃO entra neste notebook

- Detalhes técnicos do pipeline (parsers, tree traversal, formats) → nb 02
- Coleta fonte por fonte (como cada plataforma foi obtida) → nb 01
- Categorização (PG, topics, entity hierarchy, Sankey) → nb 03
- Fundamentação teórica completa → `docs/research/fundamentacao-teorica.md`
- Metodologia da categorização → `docs/research/metodologia-categorizacao-granularidade-assimetrica.md`

## Setup técnico

- Quarto .qmd com Python, renderiza pra HTML
- DuckDB via `from src.db import DuckDBManager` + `db = DuckDBManager('data/unified')`
- Parquets manuais via `pd.read_parquet('data/processed/...')`
- Mermaid pra diagramas
- `code-fold: true`, `echo: false`
- Fechar com `db.close()`

## Arquivos de referência pra ler

- `notebooks/main/01-coleta-e-extracao.qmd` — versão restaurada com storytelling bom (seções Motivação, Objetivo, Cronologia)
- `notebooks/main/01-coleta-e-extracao-v2-draft.md` — draft de planejamento com análise crítica
- `docs/research/fundamentacao-teorica.md` — enquadramento acadêmico
- `docs/research/metodologia-categorizacao-granularidade-assimetrica.md` — metodologia da categorização (seções relevantes: "dimensão autoetnográfica", "co-ativação como memória distribuída", "turtles all the way down", "inversão pragmática", "5 dias de dissecação")
- `CLAUDE.md` — contexto geral do projeto
