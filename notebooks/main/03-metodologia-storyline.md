# 03-metodologia — storyline (rascunho)

> Discussão metodológica consolidada, em 1ª pessoa, baseada em docs já escritos ao longo do projeto (`docs/research/`), memórias consolidadas, e 2 docs conceituais do GT Mixed Analysis (projeto irmão).
>
> Não é cronológica como os anteriores. É temática: fundamentação teórica → metodologia da padronização → metodologia da categorização → costura conceitual (mixed methods) → o que falta costurar.

## 1. Mapa do que existe

Antes de discutir, inventário do que já foi escrito. Nada deste bloco é texto novo — é orientação de leitura.

### Em `docs/research/` (dentro do projeto)

| Doc | Quando | O que tem |
|---|---|---|
| `fundamentacao-teorica.md` (146 linhas) | 26/mar madrugada | Design do estudo (longitudinal + autoetnografia + personal informatics), Conversation Analysis, Human-AI Interaction, posicionamento |
| `metodologia-categorizacao-granularidade-assimetrica.md` (331 linhas) | 8-10/abr (durante nb 13-15) | Granularidade assimétrica, 4 níveis, overrides, Sankey como método, inversão pragmática, retrospectiva |
| `data-profiling-enrichment.md` | 1/abr | Processo do template reescrito + enrichments de title/model/account |
| `project-enrichment-process.md` | 1/abr | Processo rodada 1 de project_group |
| `processo-dissecacao-topics.md` | 2-4/abr | Processo rodada 2 (topic/secondary) |
| `diagnostico-taxonomia-topics.md` | 5/abr | V3 (Area→Domain→Codes) — diagnóstico que não virou implementação |

### Em memory (consolidações entre sessões)

- `project_methodological_framing.md` — **4 métodos autoetnográficos sobrepostos** (autoethnography + autobiographical design + autotechnography + meta-autoetnografia). Não está na fundamentação teórica original.
- `project_analysis_framework.md` — **Cattell's Box** (6 modos × técnicas), espelho=feature em autoetnografia de AI
- `project_mixed_analysis_costura.md` — aponta pros 2 docs externos (abaixo)
- `reference_turtles_all_the_way_down.md` — recursão AI estudando AI
- `reference_sycophancy_study.md` — Cheng et al. Science 2026 (estudo sobre bajulação de IA)

### Em `~/Desktop/local-workbench/.../2025-05-27 Mixed Methods - Data Transformation/` (externo)

Dois docs do GT Mixed Analysis (projeto irmão, escritos em 5/abr/2026):

- `CONCEPTUAL-SYNTHESIS.md` (329 linhas) — von Foerster + Latour + Knorr-Cetina + Péladeau; distinção **espelho/janela**; violação dos pressupostos como informação epistemológica; taxonomia em esboço.
- `EPISTEMOLOGICAL-TAXONOMY.md` (351 linhas) — Chi-quadrado, ACM, Cluster, MDS, Sequential/Lag, Decision Tree (CHAID), Frequência Descritiva; interações entre métodos; fontes.

Importante: esses 2 docs são **insumo conceitual** deste projeto, mas fisicamente fazem parte de outro (GT Mixed Analysis). A recursão aparece aí: a teoria que o GT produziu agora vira lente pra analisar as próprias conversas que a produziram.

## 2. Fundamentação teórica (26/mar madrugada)

Foi a primeira coisa escrita. Enquanto os parsers ainda nem existiam — só tinha o `/init` algumas horas antes, 3 plataformas no `data/raw/` (DeepSeek, Qwen, Claude.ai) e a decisão de virar projeto tomada naquela tarde — abri uma sessão Claude.ai às 3h16 e pedi ajuda pra enquadrar o que estava fazendo. A classificação saiu logo: *"É um projeto híbrido entre quatro coisas: 1. Personal informatics / quantified self. 2. Autoetnografia digital. 3. Estudo longitudinal N=1. 4. Research data pipeline. Então eu classificaria como: um estudo autoetnográfico longitudinal, orientado por dados, sobre interação humano-IA"* (registrado no `00-genese-storyline.md`, Parte I).

Dali saiu `fundamentacao-teorica.md`, escrito ainda na madrugada. Seis blocos:

### 2.1 Design — mixed-design (longitudinal + transversal)

*"Acompanha os mesmos sujeitos ao longo do tempo, com coleta de dados em múltiplos pontos temporais. Permite observar mudança, evolução e relações de causalidade. Não exige grandes amostras — estudos qualitativos longitudinais podem incluir poucos participantes ou até um único sujeito (N=1)"*. O projeto combina isso com recortes transversais (comparação cross-plataforma no mesmo período) — na literatura, isso é referido como **mixed-design**. Referências: Caruana et al. 2015, Wang & Cheng 2020.

### 2.2 Autoetnografia

*"Método qualitativo onde o pesquisador estuda sua própria experiência para explorar um fenômeno cultural ou social mais amplo. [...] Requer reflexão sistemática e rigorosa (reflexive introspection)"*.

Sobre pergunta de pesquisa: *"não exige hipótese formal, mas uma pergunta-guia exploratória é recomendada para manter foco. A pergunta pode — e costuma — mudar durante o processo"*. Referências: Cunningham & Jones 2005, review CHI 2024 (31 papers).

### 2.3 Personal Informatics / Quantified Self

Li, Dey & Forlizzi (2010) — modelo de 5 estágios: **preparation, collection, integration, reflection, action**. Prática de explorar questões pessoais conduzindo estudos N-of-1 com abordagem empírica estruturada.

### 2.4 Conversation Analysis (CA)

Sacks, Schegloff & Jefferson (1974) — paper fundacional, 20.000+ citações. Conceitos-chave: **turn-taking, adjacency pairs, repair, sequence organization**.

Aplicação a LLMs: *"A aplicação de CA a chatbots e LLMs é um campo emergente que desafia conceitos clássicos como 'intersubjetividade' e 'socialidade' quando aplicados a máquinas. Estudos mostram padrões distintos em interação humano-chatbot vs humano-humano: humanos se autodivulgam mais intimamente com chatbots, e chatbots fazem mais perguntas recíprocas"* (Hill et al. 2015).

### 2.5 Human-AI Interaction (HAI)

Pesquisadores-chave: **Meredith Ringel Morris** (Google DeepMind, 34.000+ citações), **Q. Vera Liao** (U Michigan), **Saleema Amershi** (MSR, co-autora das "Guidelines for Human-AI Interaction" — CHI 2019, 18 guidelines).

Conceitos: **user adaptation, mental models** (Norman 1983), **prompt refinement** (Zamfirescu-Pereira et al. CHI 2023 — *"Why Johnny Can't Prompt"*), **self-disclosure, antropomorfismo**.

### 2.6 Posicionamento — a lacuna

O doc traça tabela comparativa com estudos longitudinais recentes: MIT Media Lab 2025 (4 semanas, N=981), Companion Chatbot Study 2025 (21 dias, N=183), ChatGPT Daily Use 2024-25 (4 semanas, N~100).

Diagnóstico direto: *"todos os estudos longitudinais encontrados são experimentais (uso instruído), curtos (3-4 semanas) e mono-plataforma. Não há estudos naturalísticos, de longa duração, multi-plataforma ou N=1 com dados de uso real espontâneo"*.

O posicionamento deste projeto:

| Dimensão | Literatura existente | Este projeto |
|---|---|---|
| Design | Experimental, controlado | Naturalístico, orgânico |
| Duração | 3-4 semanas | ~3.3 anos (dez/2022 → mar/2026) |
| Plataformas | Uma | 13 fontes (7 web + 3 CLI + 3 manual saves) |
| Método | Quantitativo (surveys) | Misto (data science + autoetnografia) |
| Participantes | Dezenas/centenas | N=1 (profundidade sobre amplitude) |
| Dados | Coletados pro estudo | Pré-existentes (uso real espontâneo) |
| Tipo de interação | Chat apenas | Chat + ferramenta de desenvolvimento (Claude Code) |

Também apareceu a sub-seção *Autoethnografia Aplicada a AI (2024-2025)* com 4 referências: **Wang 2025** (doutoranda sociologia, autoetnografia sobre LLMs no trabalho de pesquisa), **Panke 2025** (GenAI em research/teaching/instructional design), **Collaborative Autoethnography with AI Chatbots (HAI 2024)** (10 dias com chatbot da Meta, 5 estágios de relacionamento: Playing Around → Infatuation → Committing → Frustration → Enlightenment), **GenAI and me (2024)** (partnership aumentativa, lente relacional).

### 2.7 Três perguntas-guia candidatas

Ao fim do doc, três hipóteses de pergunta-guia:

1. *"Como minha relação com assistentes de AI evoluiu ao longo de ~3 anos de uso, e o que isso revela sobre adaptação humana a agentes conversacionais?"*
2. *"De que formas meu estilo de comunicação, escolha de ferramenta e nível de confiança mudaram ao longo do tempo?"*
3. *"Como a transição de chat (Claude.ai) para ferramenta de trabalho (Claude Code) transformou a natureza da interação?"*

Fecha com: *"A pergunta definitiva deve emergir do EDA — os dados revelam o que vale perguntar"*. Até hoje (14/abr) nenhuma das três foi fixada — mas o material coletado, padronizado e categorizado pelas últimas 2 semanas é exatamente o terreno onde isso vai ser decidido.

### O que releu 3 semanas depois mostra

A fundamentação tratou **autoetnografia no sentido genérico**. Os desdobramentos (autobiographical design, autotechnography, meta-autoetnografia) vieram em pesquisa posterior e ficaram em memory (`project_methodological_framing.md`) — sem reincorporação no doc original. Isso vira callout no bloco 6.

## 3. Metodologia da padronização — literate programming + data-profile como instrumento

O processo está narrado no `01-padronizacao-storyline.md` (blocos 5 e 6). Este bloco consolida só o que virou método.

O gesto que definiu essa etapa foi o do 1/abr 11h47, já documentado: *"identificamos o gap na visualização dos dados, encontramos [a saída]"* — o data-profile expõe a lacuna, e o link aponta pra enrichment. A partir daí, todo enrichment é disparado por um gap visível no template.

Em `data-profiling-enrichment.md` (registrado no commit de 1/abr 13h39), ficaram marcados **4 princípios** que emergiram:

### 3.1 Mostrar dados antes de interpretar

*"Conclusões prematuras baseadas em subconjuntos de campos levaram a erros. O caso das 147 sessões 'vazias' do Claude Code (que tinham conteúdo no campo `thinking`) só foi descoberto ao inspecionar todos os campos. Regra: `SELECT *` antes de qualquer afirmação"*.

Regra que virou memória permanente (`feedback_show_data_first.md`). Saiu de um caso concreto da própria sessão do 1/abr: inferência sobre chats sem título que veio errada porque o CC não olhou todos os campos.

### 3.2 Enrichment documentado, não automatizado

*"Cada inferência está registrada num notebook Quarto com os dados que a justificam. Não é um script que roda silenciosamente — é um documento que mostra o raciocínio, as alternativas consideradas, e as decisões tomadas. Isso é essencial pra um estudo autoetnográfico onde o pesquisador é também o sujeito"*.

Esse princípio conecta método e fundamentação. Em autoetnografia, o processo *é* dado — decisões tomadas são tão relevantes quanto os resultados delas. Pipeline silencioso rompe a rastreabilidade. Daí a opção por Quarto: texto descritivo + código + output numa ordem que reconstrói a decisão.

### 3.3 Cascata de estratégias

*"Nenhuma estratégia única resolve tudo. O enrichment de model usou 4 estratégias diferentes, cada uma cobrindo um subconjunto do gap. A ordem importa: lookup primeiro (mais confiável), depois vizinhança, depois data de lançamento, depois placeholder"*.

Exemplo concreto registrado no próprio notebook: cobertura de `model` em `conversations` passou de **29.4% para 99.9%** aplicando 4 estratégias em ordem decrescente de confiança. Placeholder (menor confiança) só pra resíduo, com flag explícita.

### 3.4 Separação entre dados parseados e curados

*"Dados do pipeline (`data/processed/`, `data/unified/`) são recalculáveis a qualquer momento. Dados curados (`data/curated/`) são resultado de decisões humanas documentadas e nunca são sobrescritos pelo pipeline"*.

Esse saiu do cenário hipotético de 30/mar 23h02 (*"pega por exemplo o cenário de amanha eu adicionar as novas sessões do claude code"*) e virou arquitetura. Os 4 parquets de enrichment por campo vivem em `data/curated/`: `generated_titles.parquet`, `enriched_models.parquet`, `enriched_accounts.parquet`, `enriched_modes.parquet`.

### O que os 4 princípios têm em comum

Todos apontam pra rastreabilidade. Cada decisão (o que mostrar, como inferir, em que ordem, onde persistir) fica num artefato consultável. Não é escolha estética — se o pesquisador é também o sujeito (como a fundamentação teórica coloca em 2.2), o método precisa permitir revisão reflexiva: ler o que foi feito, por quê, e decidir se ainda faz sentido.

É a mesma razão pela qual o `00-genese-storyline.md`, o `01-padronizacao-storyline.md`, o `02-categorizacao-storyline.md` e agora este foram escritos frase a frase na primeira pessoa. Reconstrução narrativa é parte do método, não paratexto.

## 4. Metodologia da categorização — granularidade assimétrica

O processo está narrado no `02-categorizacao-storyline.md` (3 blocos + coda). Este bloco consolida os conceitos-chave que viraram método, tal como registrados em `metodologia-categorizacao-granularidade-assimetrica.md` (8-10/abr, 331 linhas).

### 4.1 Dissolução do impasse — três modos por project_group

O V3 (Area → Domain → Codes, simétrico) travou porque forçava todos os `project_group` no mesmo eixo hierárquico. A saída foi abandonar a simetria:

> *"cada `project_group` recebe um modo, não uma posição numa hierarquia única"*.

Três modos:

- **`atômico`** — o group é a entidade. Sem estrutura interna relevante. Ex: Indrive Try, Caju.
- **`atômico+fases`** — o group é a entidade, mas tem estrutura interna acessível por drill-down. Os topics da rodada 2 viram subs internas. Ex: Sicredi, Dasa, GT Mixed Analysis.
- **`balde`** — o group não é entidade; é saco no qual o pipeline despejou conversas que não tinham casa. As entidades reais são os topics primários da rodada 2. Ex: Studies, Portfolio, Personal.

Essa separação dissolveu o impasse. Cada decisão passou a ser uma pergunta — *que modo este group tem?* — em vez de quatro perguntas simultâneas. A rodada 2, que parecia desperdiçada após o colapso do V3, foi reposicionada: pros baldes ela estava *criando entidades*; pros projetos ela estava *revelando estrutura interna*.

### 4.2 Quatro níveis + inversão visual

A hierarquia final tem quatro níveis: `PG → sub_sub → sub → entidade`. A direção visual foi decidida ao contrário da ordem cronológica do pipeline. Leitura da esquerda pra direita: origem bruta → mais granular → cluster intermediário → container.

> *"Antes dele, o Sankey forward (PG na esquerda, entidade na direita) parecia 'natural' porque acompanhava a ordem cronológica do pipeline (origem → destino), mas era cognitivamente confuso porque a granularidade visual contradizia a granularidade conceitual. Inverter a leitura — entidade à direita como destino agregador — alinhou os dois eixos"*.

### 4.3 Oito overrides, criados quando o caso exigiu

A categorização não é classificação fechada feita de uma vez. É iteração de overrides incrementais, cada um corrigindo um caso ou criando um agrupamento. Oito mecanismos, em ordem de complexidade:

1. **`entity_rename`** — merge de entidades (sucessão temporal ou guarda-chuva). Motivado pelo caso TQSA → Observatorio.
2. **`forced_sub`** — preserva identidade de um group atômico quando mergeado em outra entidade.
3. **`topic_promote`** — promove topic primário pra uma chain específica, independente do group de origem.
4. **`topic_promote_subsub`** — variação em três níveis.
5. **`entity_parent`** — demove entidade já consolidada a sub de outra. Surgiu quando Observatorio (já resultado de merge) precisou virar sub de More_Smiles.
6. **`forced_chain`** — cadeia hierárquica completa pra um PG inteiro.
7. **`conv_pg_override`** — corrige rodada 1 em conversas individuais.
8. **`conv_topic_override`** — sobrescreve primary topic de conversa específica.

> *"A ordem em que esses mecanismos surgiram não foi planejada — cada um foi criado quando um caso real exigiu. [...] Cada override é uma resposta a um caso específico do corpus, não uma estrutura imposta de cima. A complexidade do sistema cresce em proporção direta à complexidade dos dados, não além dela"*.

### 4.4 Ritmo bloco-a-bloco

Regra inegociável. Cada decisão seguiu:

> *"1. Investigar uma conversa ou grupo que aparecia 'estranho' no Sankey 2. Mostrar dados primeiro — título, source, data, snippet do conteúdo, topics atribuídos 3. Decidir o destino baseado no que os dados revelam 4. Aplicar um ou dois overrides 5. Renderizar imediatamente 6. Visualizar o resultado no Sankey 7. Continuar pro próximo caso"*.

> *"Tentativas de aplicar muitas mudanças simultaneamente sem render intermediário sempre se mostraram piores: erros se acumulam, contexto se perde, e fica difícil reverter quando algo dá errado"*.

### 4.5 Injeção das órfãs — visibilidade como método

Ao final do nb 13 restavam 1.257 conversas órfãs (sem PG, sem topic). Não apareciam no Sankey. A solução foi *não filtrar e injetar*: no nb 14, todas as órfãs viram rows com `project_group = "Sem Projeto"` e `entity_mode = "atômico"`, virando uma entidade gigante no Sankey.

> *"A injeção tem uma propriedade epistemológica relevante: ela torna o desconhecido visível. O que antes era ausência (conversas não classificadas, fora do diagrama) vira presença (uma entidade gigante 'Sem Projeto' que pesa visualmente no chart). Isso muda a relação do pesquisador com o corpus — não dá pra ignorar o que está visível"*.

### 4.6 Sankey como instrumento epistêmico

Não é ornamento. É parte do método:

> *"Tabelas e listas dão a quem lê uma forma de inventário; o Sankey dá uma forma de **fluxo**. [...] A presença de cruzamentos visuais foi sistematicamente o gatilho pra investigar: se uma linha parece estar indo pra um lugar inesperado, o que aquela conversa contém? Mais de uma vez, a investigação revelou miscategorizações da rodada 1 que ninguém tinha percebido até então"*.

Na retrospectiva de 10/abr isso foi nomeado explicitamente: *"O Sankey não comunica o resultado — gera as decisões que produzem o resultado"*.

### 4.7 Inversão pragmática — sub_sub como rótulo primário

Ao longo dos cinco dias de dissecação, apareceu um padrão não planejado: o `sub_sub`, nominalmente o nível "mais fino" da hierarquia, virou o rótulo de referência. É ele que identifica o chat no Sankey, é ele que aparece nas decisões.

> *"'Cobranded Cartão Gol Smiles' é mais informativo do que 'More_Smiles > Observatorio VOC > Cobranded Cartão Gol Smiles', porque o primeiro já *é* o projeto; o prefixo hierárquico é andaime"*.

Taxonomia êmica, não analítica:

> *"Eu não inventei categorias pra categorizar — eu descobri que os nomes que eu já usava no dia a dia eram a categoria certa. A taxonomia é êmica, não analítica"*.

Lição mais larga:

> *"em pesquisa autoetnográfica, a taxonomia não deveria ser projetada antes da leitura do corpus. O exercício de forçar hierarquia top-down (V3) falhou porque os objetos não compartilhavam forma"*.

### 4.8 Cinco camadas de natureza distinta (retrospectiva 10/abr)

Na revisão de 10/abr, ficou explícito que o que parecia ser um pipeline linear eram na verdade **camadas de natureza distinta**:

1. **Parsing e merge** — transformação estrutural, sem decisão analítica. Recalculável.
2. **Profiling** — diagnóstico de cobertura. Não produz dados novos, mapeia o estado do que chegou.
3. **Imputation** — preenchimento de campos faltantes (title, model, account, mode). O campo *deveria* estar lá; a fonte não exportou.
4. **Enrichment** — criação de dimensões novas (project_group, topics). *"Nenhuma plataforma exporta 'a que grupo cross-plataforma esta conversa pertence'"*. Augmentação de dados.
5. **Categorização/taxonomia** — a hierarquia de 4 níveis com modos assimétricos. *"É análise, não dado. [...] Cada entry nos dicts de override é uma decisão do pesquisador, não uma transformação computacional"*.

Consequência direta pra reprodutibilidade:

> *"Parsing é reprodutível mecanicamente: rode o script, sai o mesmo resultado. Imputation é reprodutível com os mesmos insumos. Enrichment e categorização não são reprodutíveis no sentido técnico — dependem de julgamento humano, contexto profissional, memória episódica. Se outro pesquisador aplicasse o mesmo processo ao mesmo corpus, os PGs e as entidades seriam diferentes. Isso não é falha — é a natureza de pesquisa qualitativa"*.

### 4.9 A fadiga como variável metodológica

Reconhecimento do doc — subproduto não previsto da dissecação em 5 dias:

> *"Em várias decisões eu abri mão da pureza em favor do fechamento. [...] Os primeiros sub_subs criados (dias 1-2) são mais específicos, carregam mais nuance. Os últimos (dias 4-5) são mais genéricos, mais 'aceitar que tá bom'. Uma futura re-categorização com tempo ilimitado provavelmente subdividiria alguns desses sub_subs finais — mas também correria o risco de nunca fechar. Momentum vence pureza"*.

E a implicação que fecha o bloco, registrada no fechamento do doc:

> *"Metodologia autoetnográfica honesta precisa incluir as decisões feitas sob fadiga, porque elas refletem o estado cognitivo real do pesquisador interagindo com o próprio arquivo. Uma re-categorização futura 'perfeita' seria menos verdadeira que essa, porque apagaria a marca temporal da fadiga"*.

### 4.10 Turtles all the way down

O doc encerra com uma observação que amarra método e objeto:

> *"O método que eu usei pra categorizar o próprio corpus é instância do fenômeno que o corpus documenta. Turtles all the way down"*.

Categorizar 3.268 conversas humano-AI exigiu co-ativação humana + IA + filesystem como sistema cognitivo distribuído. Isso é autoetnografia de interação humano-IA feita *usando* interação humano-IA. A recursão não é ironia — é o material do estudo.

## 5. Costura conceitual — GT Mixed Analysis como fundamentação teórica externa

Dois docs escritos no dia **5/abr/2026**, durante uma sessão de discussão sobre a genealogia do projeto. Estão em `~/Desktop/local-workbench/My PROJECTS/Mixed methods/2025-05-27 Mixed Methods - Data Transformation/` — projeto irmão, parte do project_group "GT Mixed Analysis" dentro deste dataset:

- `CONCEPTUAL-SYNTHESIS.md` (329 linhas) — costura entre von Foerster + Latour + Knorr-Cetina + Péladeau
- `EPISTEMOLOGICAL-TAXONOMY.md` (351 linhas) — desenvolvimento célula a célula da matriz técnica × R/Q

Eles foram articulados **cruzando 123 conversas do GT Mixed Analysis + 443 conversas do Qualia Coding**. Ou seja: o mesmo método que este projeto usa pra reconstruir narrativa (puxar conversas cross-plataforma e costurar) foi o que produziu esses docs teóricos. A fundamentação teórica do GT foi produzida *usando* o dataset que este projeto estuda.

### 5.1 A proposta em uma frase

Do `CONCEPTUAL-SYNTHESIS.md`:

> *"Mixed analysis é operar R-analysis e Q-analysis sobre o mesmo corpus codificado, alternando a unidade de análise. Cada modo é uma observação de segunda ordem sobre o outro. O pesquisador não está fora do sistema — seus códigos são parte do dado. A geometria que emerge (ACM, MDS, clusters) não é 'a verdade' — é uma inscrição a mais na cadeia de Latour. Mas é uma inscrição que revela padrões invisíveis ao olho qualitativo puro: coocorrências não-óbvias, agrupamentos não-intencionais, vazios significativos"*.

### 5.2 Os 4 teóricos e suas funções

| Teórico | Pergunta que responde | Aplicação |
|---|---|---|
| **Heinz von Foerster** (cibernética de 2ª ordem) | O que muda epistemologicamente ao inverter a unidade de análise? | R = observação de 2ª ordem (espelho); Q = retorno à 1ª ordem (janela). O ciclo R→Q→recodificação→R calibra espelho→janela assintoticamente |
| **Bruno Latour** (inscrições em cascata) | O que acontece com os dados a cada transformação? | Cada camada é inscrição em cascata (fala → transcrição → segmento codificado → matriz binária → mapa geométrico). Quantitizar = subir a cadeia; qualitizar = descer |
| **Karin Knorr-Cetina** (objetos epistêmicos) | Por que a análise não converge? | Códigos são objetos epistêmicos incompletos; geram perguntas em vez de respostas definitivas. O loop recursivo é recurso, não defeito |
| **Normand Péladeau** (R-mode/Q-mode) | Como isso se chama formalmente? | Primeira aparição explícita na literatura de mixed methods (2021, Routledge). Terminologia vem de quem constrói ferramentas QDA |

Um princípio central de von Foerster, citado no doc:

> *"Não vemos que não vemos."*

Toda observação de 1ª ordem tem pontos cegos. A observação de 2ª ordem revela esses pontos cegos. Na ACM: os **vazios** no biplot são os pontos cegos da codificação.

### 5.3 Espelho/janela — contribuição original

Contribuição do projeto, não encontrada na literatura varrida (20 referências documentadas em REFERENCES.md):

- **Espelho**: R-analysis revela como **o pesquisador** organizou os dados. Se sempre aplica MEDO junto com EVITAÇÃO, eles aparecem juntos no cluster — não porque o fenômeno os une, mas porque o padrão de codificação os une.
- **Janela**: revela algo sobre **o fenômeno**. Se MEDO e EVITAÇÃO aparecem juntos porque os participantes realmente os vivem juntos, o cluster captura algo real.

> *"O output visual é idêntico. O dendrograma é o mesmo. A geometria do MDS é a mesma. A diferença é epistemológica, não visual. Não dá pra saber qual é qual olhando pro gráfico"*.

Indicadores operacionais propostos:
- **Colinearidade** (phi > 0.7 entre códigos): sinal de espelho
- **Inter-rater agreement**: único mecanismo que transforma espelho em janela de forma verificável
- **Vazios no biplot**: pontos cegos da codificação (*"não vemos que não vemos"*)

### 5.4 Violação dos pressupostos como informação epistemológica

Posição que emerge da costura, também não encontrada na literatura:

> *"quando ferramentas estatísticas multivariadas (ACM, MDS, cluster) são aplicadas sobre output de codificação qualitativa, os pressupostos são sistematicamente violados — e essa violação não é defeito metodológico, é informação epistemológica"*.

A tabela original cobre 4 pressupostos (independência, homogeneidade, N suficiente por categoria, estabilidade) × o que cada violação revela via qual teórico. A implicação central:

> *"A violação dos pressupostos é o mecanismo pelo qual a R-analysis tende a ser espelho. Se os pressupostos fossem satisfeitos, a geometria refletiria mais o fenômeno — mais janela. Como não são, reflete mais o codificador — mais espelho. Mas isso não invalida a análise. É informação de segunda ordem: o pesquisador aprendendo sobre seu próprio processo de conhecer"*.

### 5.5 A matriz epistemológica — técnica × R/Q × tradição

O `EPISTEMOLOGICAL-TAXONOMY.md` desenvolve célula a célula o que cada técnica revela, aplicada sobre dados categorizados por humanos. Sete técnicas, cada uma de uma tradição diferente:

| Método | Origem | Tradição | Gradiente espelho/janela |
|---|---|---|---|
| **ACM** | Benzécri 1960s | Escola francesa — geometria > probabilidade, anti-pressupostos | **Mais robusto** — Benzécri recusava pressupostos distribucionais |
| **Chi-quadrado** | Pearson 1900 | Inferência clássica | **Mais sofre** — depende de independência que não existe |
| **Cluster** | Sokal & Sneath 1963 | Taxonomia biológica | **Intermediário** |
| **MDS** | Torgerson 1952 / Shepard 1962 | Psicofísica | **Robusto** — distâncias, não frequências. *"hermenêutica visual"* (Suerdem) |
| **Sequential/Lag** | Bakeman & Gottman 1997 | Etologia | **Mais perto do contexto** — ambiguidade narrativa vs. ordem de leitura |
| **Decision tree (CHAID)** | Kass 1980 | Marketing/segmentação | **Q-mode mais janela** |
| **Frequência descritiva** | — | Contagem básica | **Violação mais sutil** — contagens brutas não são comparáveis entre registros de tamanhos diferentes |

A proposta:

> *"As técnicas não são intercambiáveis epistemologicamente. [...] Escolher a técnica não é só escolha metodológica — é escolha epistemológica"*.

E crucialmente: essa análise não é exclusiva de codificação qualitativa. Aplica-se a **qualquer matriz retangular onde humanos categorizaram registros** — repositório de insights de UX, biblioteca, base de tickets, corpus de artigos, CRM com tags, survey aberta codificada. O dataset deste projeto inclusive.

### 5.6 A recursão — turtles all the way down, camada teórica

Três pontos onde as duas camadas colidem:

1. **Esses docs foram produzidos dentro do corpus que este projeto estuda.** A sessão de 5/abr cruzou conversas do GT Mixed Analysis + Qualia Coding pra articular a costura. As conversas estão no dataset; a teoria que saiu delas agora serve como lente pra olhar o dataset.

2. **A taxonomia é aplicável a este próprio dataset.** O trabalho dos blocos 1-3 do `02-categorizacao-storyline.md` (rodada 1, rodada 2, entity hierarchy) é *categorização humana sobre registros de conversas*. Se aplicarmos a matriz espelho/janela à nossa categorização, as mesmas perguntas aparecem: os sub_subs refletem o fenômeno ou o codificador? A inversão pragmática (sub_sub como rótulo primário) seria um caso de colinearidade disfarçada?

3. **A fundamentação teórica externa não estava prevista em 26/mar.** O `fundamentacao-teorica.md` original não cita von Foerster, Latour, Knorr-Cetina, Péladeau, nem *Mixed analysis* como objeto teórico deste projeto. Eles entraram pelo GT como projeto analisado — e agora são teoria aplicada.

A última branch aberta do `CONCEPTUAL-SYNTHESIS.md`:

> *"Meta-análise do JMMR como validação empírica: o corpus de 346 artigos do JMMR (1997-2024, Onwuegbuzie 2025: 55 mencionam quantitizing) poderia ser codificado com a taxonomia epistemológica como codebook. [...] Mixed analysis sobre mixed analysis — mise en abyme como método"*.

Aplicada ao nosso caso: **autoetnografia de interação humano-IA produzindo teoria de mixed analysis que serve pra categorizar autoetnografia de interação humano-IA**. Mise en abyme como método, não como problema.

## 6. Callouts — o que falta costurar

Pontos onde material existe mas não está consolidado. Cada um marca uma costura pendente — lugar onde um memory, um doc externo ou uma observação isolada precisa entrar em `docs/research/` como parte da metodologia formalizada.

### 6.1 Os 4 métodos autoetnográficos sobrepostos

A `fundamentacao-teorica.md` (bloco 2.2) trata **autoetnografia no sentido genérico**. Os 4 tipos sobrepostos estão só em memory (`project_methodological_framing.md`):

1. **Autoethnography** clássica — trajetória pessoal como dado
2. **Autobiographical Design** (Neustaedter & Sengers 2012) — pesquisador como designer-usuário (Qualia Coding é o caso)
3. **Autotechnography** (Gaver & Gaver 2023) — tecnologia co-produziu conhecimento
4. **Meta-autoetnografia** — usar AI pra reconstruir como usou AI pra construir conhecimento

Costura pendente: incorporar na `fundamentacao-teorica.md` como seção nova (talvez 2.2.1-2.2.4 ou 2.6). O review CHI 2024 (Kaltenhauser, Stefanidi & Schöning, 31 papers) não cobre essa sobreposição de 4 camadas com dados cross-plataforma recuperados programaticamente — é onde a contribuição original se localiza.

### 6.2 Framework analítico (Cattell's Box) sem doc formal

O memory `project_analysis_framework.md` mapeia os **6 modos de Cattell × técnicas estatísticas** aplicados a este dataset. Tem hipóteses testáveis concretas, unidade de análise por modo, recorte temporal. Mas **nenhum doc em `docs/research/`** formaliza isso.

Costura pendente: criar `docs/research/framework-analitico.md` derivando do memory, incorporando o mapeamento Cattell × técnicas. Pré-requisito metodológico pro 04-analise.

### 6.3 Espelho/janela aplicado ao próprio dataset

A matriz epistemológica (seção 5.5) vale pra *"qualquer matriz retangular onde humanos categorizaram registros"*. O dataset deste projeto é um caso — 3.268 convs × 4 níveis de categorização é exatamente esse formato. Mas nunca foi olhado com essa lente.

O memory `project_analysis_framework.md` já declara a posição: *"Neste caso autoetnográfico, espelho É o achado"*. Diferente do caso do GT (onde espelho era ruído), aqui espelho é feature — o objetivo é entender a própria trajetória.

Costura pendente: análise efetiva (ACM dos topics, cluster das plataformas, MDS dos períodos) com interpretação explícita de que tipo de informação cada técnica produz neste contexto.

### 6.4 A inversão pragmática vista pela matriz epistemológica

A decisão do bloco 4.7 — **sub_sub como rótulo primário, taxonomia êmica, labels vernaculares** — é, pela matriz espelho/janela, uma decisão espelho admitida. *"Eu não inventei categorias pra categorizar — eu descobri que os nomes que eu já usava no dia a dia eram a categoria certa"* é declaração de espelho consciente. Isso é coerente com *"espelho É o achado"* (6.3), mas a conexão explícita entre os dois nunca foi feita.

Costura pendente: um parágrafo em `metodologia-categorizacao-granularidade-assimetrica.md` conectando a inversão pragmática à posição teórica da matriz espelho/janela. Pequena, mas amarra.

### 6.5 A fundamentação teórica original não cobre mixed analysis

`fundamentacao-teorica.md` (26/mar madrugada) fala de Conversation Analysis, Human-AI Interaction, autoetnografia genérica, personal informatics. **Não fala de mixed analysis, observação de 2ª ordem, inscrições em cascata, ou R/Q-mode** — que são a carga teórica pesada trazida em 5/abr via os docs do GT.

Isso não é erro; a teoria chegou depois. Mas a fundamentação continua como se 5/abr não tivesse acontecido.

Costura pendente: seção nova em `fundamentacao-teorica.md` (pós 3.4 Autoethnografia Aplicada a AI) incorporando von Foerster, Latour, Knorr-Cetina, Péladeau. A síntese já existe em `CONCEPTUAL-SYNTHESIS.md` — precisa ser referenciada/destilada aqui.

### 6.6 As 3 perguntas-guia continuam candidatas

`fundamentacao-teorica.md` (bloco 2.7) lista 3 perguntas-guia exploratórias e fecha com *"A pergunta definitiva deve emergir do EDA — os dados revelam o que vale perguntar"*. Até hoje nenhuma foi fixada.

O trabalho desses storylines (00, 01, 02, 03) já é material suficiente pra **decidir ou refinar** uma pergunta. A reconstrução narrativa do processo revela o que importou de fato.

Costura pendente: refinar as 3 candidatas à luz do que a reconstrução revelou. Possivelmente fundi-las numa quarta formulação que cubra os 4 métodos autoetnográficos (6.1).

### 6.7 A série canônica como artefato meta-autoetnográfico

Os 4 storylines (`00-genese`, `01-padronizacao`, `02-categorizacao`, `03-metodologia`) são ao mesmo tempo **documentação do método** e **instância do método**. Foram produzidos pelo mesmo sistema cognitivo distribuído que eles descrevem (humano + AI + filesystem). Cada um usou o dataset pra reconstruir o processo que produziu o próprio dataset.

Isso é o exemplo mais direto de **meta-autoetnografia** do projeto — e não está formalizado como contribuição em lugar nenhum. Aparece implicitamente nos 4 docs e em `project_methodological_framing.md`, mas nunca foi nomeado como resultado.

Costura pendente: seção em `docs/research/` (ou no próprio 03) declarando que a série canônica *é* o output da meta-autoetnografia, não só relato dela. Isso muda o status dos 4 documentos — de paratexto pra dado.

### 6.8 Camadas de natureza distinta não integradas à fundamentação

A retrospectiva de 10/abr (bloco 4.8) identificou 5 camadas de natureza distinta no pipeline: parsing, profiling, imputation, enrichment, categorização. Cada uma com critério próprio de reprodutibilidade. Essa distinção é central pra posicionar o projeto na literatura — mas vive só em `metodologia-categorizacao-granularidade-assimetrica.md`.

Costura pendente: integrar à `fundamentacao-teorica.md` como seção que conecta as 5 camadas a debates metodológicos relevantes (ex: reprodutibilidade em pesquisa qualitativa, valor de julgamento humano vs. algorítmico, papel da documentação de decisões).

---

## Fim do 03 — o que ficou consolidado e o que segue

Cinco blocos de conteúdo cobriram:

- **Fundamentação teórica original** (26/mar) — base longitudinal + autoetnografia + CA + HAI + personal informatics
- **Metodologia da padronização** — 4 princípios emergentes, literate programming, data-profile como instrumento
- **Metodologia da categorização** — granularidade assimétrica, 8 overrides, Sankey como método, 5 camadas de natureza distinta, inversão pragmática, fadiga como variável metodológica
- **Costura conceitual externa** (GT Mixed Analysis) — 4 teóricos, espelho/janela, violação dos pressupostos como informação, matriz técnica × R/Q × tradição
- **8 callouts** — lacunas explícitas entre o que existe em memory/docs externos e o que está formalizado em `docs/research/`

A série canônica fecha aqui com os 4 storylines em 1ª pessoa (00, 01, 02, 03). O que vem depois é análise em cima desse material — o **04-analise-storyline.md** (ou outro nome), que deve aplicar o framework da seção 6.2 (Cattell × técnicas) sobre o dataset, com a lente espelho/janela (seção 6.3) como posicionamento epistêmico.

Antes do 04, faz sentido executar alguns dos callouts — especialmente 6.1 (4 métodos sobrepostos na fundamentação), 6.2 (criar doc formal do framework analítico) e 6.6 (refinar a pergunta-guia). Isso evita que o 04 comece sem base consolidada.
