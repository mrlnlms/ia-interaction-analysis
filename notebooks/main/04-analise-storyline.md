# 04-analise — storyline (rascunho)

> Análise empírica do dataset categorizado, em 1ª pessoa, aplicando o framework analítico (`docs/research/framework-analitico.md`). As análises rodam em notebooks executores sob `notebooks/analysis/main-04/`; este storyline costura os achados em narrativa.
>
> Escrito em 14/abr/2026, após a série canônica 00-03 ter consolidado fundamentação, pipeline, taxonomia e metodologia.

---

## 1. O que este notebook responde

O 04 é onde as perguntas-guia do projeto (fundamentação, seção 5.2) encontram dado. Duas perguntas-guia:

**Pergunta A (fenômeno)**: *"Como a interação humano-AI multi-plataforma ao longo de ~3.3 anos co-produziu uma trajetória intelectual N=1, e que padrões emergem?"*

**Pergunta B (método)**: *"Como a sobreposição de 4 camadas autoetnográficas opera, e que contribuição metodológica oferece?"*

A estratégia: aplicar 5 análises mapeadas no `framework-analitico.md` (Cattell × técnicas), cada uma com uma lente espelho/janela explícita. As 5 análises não são independentes — elas se corrigem mutuamente. Uma mostra onde a outra falha.

Cinco notebooks executores, cada um respondendo uma hipótese:

1. `01-pmode-evolution.qmd` — P-mode: como os topics evoluíram ao longo dos 4 anos
2. `02-qmode-platforms.qmd` — Q-mode: como as 10 plataformas se agrupam
3. `03-rmode-topics.qmd` — R-mode: estrutura semântica dos topics (e o achado nulo que reformulou a pergunta)
4. `04-sequential-rmode.qmd` — genealogia como sequência temporal
5. `05-platform-signatures.qmd` — perfis distintivos e profundidade por plataforma

---

## 2. Panorama descritivo — o terreno

Antes das análises, o que o dataset contém hoje (14/abr/2026):

- **3.268 conversas human_ai** distribuídas em 10 fontes, dez/2022 → mar/2026 (~3.3 anos)
- **3.268/3.268 categorizadas** em hierarquia de 4 níveis (PG → entity → sub → sub_sub)
- **152 topics** no vocabulário controlado, **16 topic_types**
- **39 project_groups** cross-plataforma

Três coisas que saltam já na volumetria:

**ChatGPT tem 36% das conversas, Claude Code tem 76% das mensagens.** Duas métricas, duas dominâncias diferentes. ChatGPT ganha em diversidade temporal (3.3 anos); Claude Code ganha em densidade por conversa (~400 msgs/conv vs ~14 do ChatGPT). Qualquer análise que trate mensagem como unidade vira análise de Claude Code; por isso todas as análises aqui usam **conversa como unidade**.

**As 3 CLI tools (Claude Code, Codex, Gemini CLI) entraram todas em Fev/2026.** Um mês, três ferramentas. Mudança comportamental em lote.

**Volume cresce acelerado**: 2023 (404), 2024 (390), 2025 (550), 2026 (666 em 3,5 meses). 2026 supera todos os anteriores em um trimestre.

---

## 3. P-mode — evolução temporal dos topics

Ver `notebooks/analysis/main-04/01-pmode-evolution.html`.

### Pergunta

*"Os temas de 2023 (PKM, DataviewJS, design ethics inicial) vs 2025-26 (mixed analysis, von Foerster, Qualia Coding) — como o espaço migra?"*

### Achados

- **Composição por `topic_type` muda substancialmente**: 2023 tem `learning` (120) forte e `project` (229); 2025 adiciona `sub-project` (96), `exploration` (62), `deep-dive` (66); 2026 explode em `project` (608).
- **Heatmap topic × ano** mostra projetos "persistentes" (Obsidian Qualia Coding aparece em 2024-25-26) vs projetos pontuais (Indrive Try só em um ano).
- **MDS dos 4 anos no espaço de topics**: os anos não formam uma linha reta — 2023 e 2024 estão próximos (continuidade), 2025 começa a se deslocar, 2026 está distante (ruptura). Há migração substantiva do "espaço intelectual" nesse último ano.

### Interpretação

A trajetória não foi linear. O período 2022-2024 é dominado por `learning` (o pesquisador estudando, explorando áreas) e `project` (trabalhos pontuais). 2025 vê aparecer `sub-project`, `exploration` e `deep-dive` — indicando projetos mais complexos, desmembrados em fases, e mergulhos temáticos. 2026 converte quase tudo em `project` concentrado, reflexo da entrada das CLI tools e da consolidação em frentes de trabalho específicas (Qualia Coding, Mirror Plugin, este projeto).

### Posição epistêmica

**Espelho produtivo** — a evolução revelada é a do próprio observador, não de um fenômeno externo. É exatamente o achado autoetnográfico que a Pergunta A procura.

---

## 4. Q-mode — cluster das plataformas

Ver `notebooks/analysis/main-04/02-qmode-platforms.html`.

### Pergunta

*"Gemini e Qwen ficam juntas? Claude.ai e ChatGPT separadas? Claude Code forma cluster próprio?"*

### Achados

- **Heatmap plataforma × topic_type (%)** mostra padrão forte:
  - CLIs (claude_code, codex, gemini_cli) têm ~90-97% em `project` — perfil dev-heavy
  - ChatGPT tem 48% `project`, 21% `learning`, 7.7% `theme`, 7.7% `sub-project` — perfil diversificado
  - Claude.ai tem 69% `project`, 14% `deep-dive`, 6% `exploration` — perfil intermediário
- **Dendrograma hierárquico**: 3 CLIs formam cluster baixo (muito próximas), web-chats formam outro grupo
- **MDS**: Claude Code isolado num canto, CLIs próximas entre si, chats web no centro, NotebookLM outlier

### Interpretação

As plataformas **não são intercambiáveis** na prática do pesquisador. Há especialização clara:

- CLIs = ferramenta de trabalho em projeto específico (dev, categorização, pipeline)
- ChatGPT = múltiplos usos (learning, exploração, projetos, estudos)
- Claude.ai = deep-dive e exploração temática (sessões longas investigativas)
- NotebookLM = caso à parte (RAG, majoritariamente sources sem chat)

Isso é **janela** — as affordances das plataformas são fato externo ao pesquisador, e o padrão de uso reflete adaptação às ferramentas.

### Posição epistêmica

**Janela**, com ressalva: o dado em si vem de decisões do pesquisador (onde usar cada ferramenta). Mas as decisões refletem affordances reais — interface, contexto, limitações técnicas.

---

## 5. R-mode — estrutura semântica dos topics

Ver `notebooks/analysis/main-04/03-rmode-topics.html`.

### Pergunta original e sua reformulação

Pergunta original: *"'GT Mixed Analysis', 'Qualia Core', 'Obsidian Qualia Coding' formam cluster no espaço semântico dos topics?"*

**Sanity check no dado bruto** (antes de rodar qualquer análise):

| Par | Coocorrência em conv |
|---|---|
| Pre-GT Mixed Analysis × GT Mixed Analysis | 62 (todas) |
| GT Mixed × Qualia Core | 0 |
| GT Mixed × Obsidian Qualia Coding | 1 |
| Qualia Core × Obsidian Qualia Coding | 0 |
| Sicredi × Statistics | Sicredi não é topic |

O achado é importante. A estrutura `primary + secondary` que o nb 15 construiu é quase-exclusiva: cada conv tem 1 primary + 0-1 secondary. **Topics "conceitualmente relacionados" não coocorrem** — porque relação conceitual não implica multi-membership formal. Se um chat é do Qualia Core, ele é *do* Qualia Core; não é simultaneamente do Qualia Coding.

### Achado metodológico

A hipótese original pressupõe que relação entre topics = coocorrência. **Isso falha no dado**. A categorização do 02 força escolha exclusiva, então R-mode de coocorrência simples não captura a genealogia narrativa. Três caminhos possíveis:

1. **Reformular em nível superior** (PGs em vez de topics) — feito na Hipótese 4
2. **Usar similaridade de perfil cross-plataforma** em vez de coocorrência — topics que aparecem nas mesmas ferramentas
3. **Descartar a hipótese** — assumir que coocorrência não é a técnica adequada

Segui o caminho 2. O notebook produz cluster hierárquico e MDS dos 40 topics mais frequentes baseado em perfil de distribuição entre as 10 plataformas.

### Achados da análise reformulada

- Clusters emergem **por plataforma** — topics que só aparecem no Claude Code agrupam; topics que aparecem em Claude.ai+ChatGPT agrupam; topics exclusivos do ChatGPT agrupam
- A estrutura semântica do vocabulário do pesquisador **não é visível por R-mode clássico** quando a coocorrência é forçada a ser exclusiva
- A geometria que emerge é mais sobre *onde* o tema foi discutido que sobre *o que* o tema é

### Posição epistêmica

Ambígua. Topics são espelho (categorização humana), mas a distribuição cross-plataforma é janela parcial (affordances). O cluster revelado é mistura — onde uso cada ferramenta × como categorizei o uso.

---

## 6. Sequential R-mode — a genealogia aparece no tempo

Ver `notebooks/analysis/main-04/04-sequential-rmode.html`.

### Pergunta

*"A genealogia narrativa (Sicredi → GT Mixed Analysis, Obsidian Qualia Coding ↔ Mirror Plugin, TQSA → Onboarding Smiles) aparece como sequência temporal no dado?"*

A resposta curta: **sim**, e muito mais forte que qualquer análise anterior.

### Achados

- **Triângulo Obsidian confirmado**: Qualia Coding ↔ Mirror Plugin ↔ Qualia Core formam ciclo bidirecional denso
  - Qualia Coding → Mirror Plugin: 21 transições
  - Mirror Plugin → Qualia Coding: 21
  - Qualia Coding → Qualia Core: 25
  - Qualia Core → Qualia Coding: 21
  - Mirror Plugin ↔ Qualia Core: 15 + 15
- **TQSA ↔ Onboarding Smiles** (11 + 10) confirma a sucessão documentada no `02-categorizacao-storyline.md`
- **Studies ↔ Portfolio** (24 + 19) — alternância entre dois "baldes" da categorização
- **GT Mixed Analysis não aparece nas top transições concentradas**: 117 convs mas transições dispersas por muitos PGs diferentes. É um projeto **costurador**, não um par exclusivo

### Z-scores (observado vs esperado sob aleatoriedade)

Células com z > 2 no heatmap mostram transições significativamente acima do acaso. A maioria são diagonais (continuidade dentro do mesmo PG) + os pares bidirecionais listados acima.

### Interpretação

A genealogia narrativa **existe no dado**, mas só via análise temporal. Os três plugins Obsidian não são projetos isolados — são um único trabalho distribuído, alternando foco conforme necessidade. TQSA virou Observatorio que virou Onboarding Smiles em sucessão cronológica clara.

GT Mixed Analysis funciona como **hub teórico** — chats de GT são precedidos e seguidos por muita coisa diferente, porque o projeto teórico é referência que puxa de vários lugares. Isso é consistente com o papel narrativo documentado no 00 (Parte I): o GT é o que une Sicredi, Qualia Coding, Foundations, etc.

### Posição epistêmica

**Mais janela que espelho** — a sequência temporal é fato do dado (ordem dos timestamps), não decisão de codificação. O que pode ser espelho entra como input (classificação prévia dos PGs), mas a lógica de transições é extraída.

---

## 7. Platform Signatures — perfis e profundidade

Ver `notebooks/analysis/main-04/05-platform-signatures.html`.

### Perguntas (Hipóteses 5 e 6)

*"Fonte × topic_type — Claude Code tem mais 'project'? ChatGPT mais 'learning'?"*

*"Distribuição de message_count por fonte × topic — existem perfis de profundidade diferentes?"*

### Achados

**Chi² resíduos padronizados** mostram perfis distintivos marcantes:

- CLIs: excesso forte de `project`, ausência total de outros types (z < -2 em learning, theme, deep-dive)
- ChatGPT: excesso de `learning` (+), `theme` (+), `personal` (+)
- Claude.ai: excesso de `deep-dive` (+), `exploration` (+), `sub-project` (+)
- NotebookLM: excesso de `exploring-ideas` (via chats criados) — mas volume pequeno

**Profundidade (message_count)**:

- Claude Code é outlier forte — mediana ~300 msgs/conv, distribuição deslocada 1-2 ordens de grandeza acima das outras
- ChatGPT tem mediana ~6-10 msgs/conv
- NotebookLM tem mediana <1 (muitos notebooks sem chat)

**Topic × profundidade (top 30)**: Obsidian Qualia Coding aparece no extremo direito da faixa Claude Code (centenas de msgs/conv) — é o projeto-denso do dataset.

### Interpretação

Plataformas têm **signatures distintivas** claras:
- CLIs = dev/project, denso, por foco
- Claude.ai = deep-dive, exploração, sessões longas temáticas
- ChatGPT = misto com viés pra learning e miscelânea
- NotebookLM = RAG, principalmente ingestão de fontes

Os resíduos chi² não são inferência (pressupostos violados, N=10, dependência) — são **descritivos**. Mostram onde cada plataforma se afasta do perfil médio. Conforme o framework previa (seção 4.3 da fundamentação teórica), a violação dos pressupostos é informação: o fato de que CLIs são quase-exclusivamente "project" é a assinatura delas, não artefato estatístico.

### Posição epistêmica

- Perfil de uso: **janela** (affordances das ferramentas)
- Profundidade: **janela** (limites técnicos e contexto de uso)
- topic_type: **espelho** (categorização humana)
- Combinação revela como humano+ferramenta co-produzem perfil de uso

---

## 8. Síntese — respondendo às perguntas-guia

### Pergunta A (fenômeno)

> *"Como a interação humano-AI multi-plataforma ao longo de ~3.3 anos co-produziu uma trajetória intelectual N=1, e que padrões emergem?"*

**Resposta empírica, baseada nas 5 análises**:

A trajetória documentada não é monolítica. Opera em **três camadas simultâneas**:

1. **Camada temática** — o que estou investigando muda substancialmente ao longo do tempo (P-mode). 2023: PKM, learning, design ethics. 2025: mixed analysis, von Foerster, Qualia Coding. 2026: projetos concentrados.

2. **Camada ferramental** — cada plataforma ocupa um nicho de uso (Q-mode, Signatures). CLIs pra dev, Claude.ai pra deep-dive, ChatGPT pra aprender e miscelânea, NotebookLM pra RAG. Não há fungibilidade significativa.

3. **Camada genealógica** — projetos não são ilhas; alternam em sequência temporal (Sequential R-mode). Qualia Coding, Mirror Plugin, Qualia Core formam sistema vivo; TQSA → Observatorio → Onboarding Smiles é sucessão; GT Mixed Analysis é hub teórico que puxa de muitos lugares.

As três camadas operam juntas. A análise empírica confirma que a trajetória intelectual **é co-produção**: temas emergem como resposta a affordances disponíveis, ferramentas são escolhidas como resposta a temas, e sucessões temporais revelam que projetos convergem em ciclos — não são lineares.

### Pergunta B (método)

> *"Como a sobreposição de 4 camadas autoetnográficas opera, e que contribuição metodológica oferece?"*

**Resposta empírica, baseada no processo de produzir o 04**:

- **Autoethnography clássica**: o dataset É a trajetória. Nada foi coletado pra pesquisa — tudo existia antes
- **Autobiographical design**: o Qualia Coding aparece no dataset como topic com 396 convs (maior volume) — é trabalho técnico construído pelo pesquisador, não referência externa
- **Autotechnography**: os 5 notebooks deste 04 foram produzidos em co-ativação com AI. Hipótese 1 falhou porque eu (AI) pressupus relação por coocorrência; o sanity check humano mostrou que não bate; reformulamos juntos. Sem co-ativação, teria havido só o silêncio do achado nulo
- **Meta-autoetnografia**: este storyline analisa o próprio arquivo do projeto que o contém. Os 5 notebooks executores, junto com o storyline, são dado autoetnográfico simultâneo — os commits deste trabalho vão entrar no dataset na próxima re-execução do pipeline, e análises futuras vão ler essas conversas que estão sendo escritas agora

**Contribuição metodológica**: pesquisa autoetnográfica de interação humano-AI pode ser **quantitizada sem perder caráter qualitativo**, desde que (a) a taxonomia seja êmica (labels do pesquisador), (b) cada análise declare sua posição espelho/janela, (c) violações de pressupostos sejam lidas como informação, (d) o processo de análise seja ele mesmo registrado e considerado dado.

---

## 9. Posição epistêmica global — espelho, janela, ambos

Consolidando o que cada análise opera:

| Análise | Gradiente | Razão |
|---|---|---|
| P-mode (3) | **Espelho produtivo** | Topics são categorização humana; evolução revela observador |
| Q-mode (4) | **Janela** | Affordances das plataformas são externas |
| R-mode (5) | **Ambíguo** | Topics são espelho; distribuição cross-plataforma é janela |
| Sequential (6) | **Mais janela** | Sequência temporal é fato do dado |
| Signatures (7) | **Misto** | topic_type espelho; profundidade janela; combinação co-produzida |

O framework analítico (`framework-analitico.md`, seção 5.3) previu esses gradientes. O dataset confirma — e as análises nas quais o pesquisador tem mais influência categorizadora (R-mode, P-mode) são **exatamente as mais autoetnograficamente reveladoras**. Espelho não é bug; é feature quando o objeto da pesquisa é a própria trajetória mediada.

---

## 10. O que o 04 deixa para o 05

- **Análises de segundo nível**: cruzar eixos (ex: P-mode + Q-mode — como a especialização das plataformas evoluiu?)
- **Contexto qualitativo**: voltar a chats específicos nos momentos-chave identificados (transições, saltos temporais)
- **Validação empírica**: comparar achados quantitativos com a narrativa reconstruída nos storylines 00-03
- **Aplicação da taxonomia externa**: aplicar explicitamente EPISTEMOLOGICAL-TAXONOMY.md (técnica × R/Q × tradição) pra cada análise, preenchendo a matriz que está em esboço

O 04 fechou o primeiro ciclo analítico. O 05 (se existir) aprofunda ou pivota.
