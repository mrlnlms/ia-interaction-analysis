# Categorização por granularidade assimétrica — método

Registro metodológico do processo de categorização cross-projeto aplicado ao corpus de ~3.200 conversas humano-AI do estudo. Foco no processo, não nos números.

## Ponto de partida — o impasse do V3

A primeira tentativa de organizar o corpus foi o modelo V3, que propunha uma hierarquia tripla e simétrica: **Area → Domain → Codes**, com cada conversa atravessando os três níveis. A intenção era importar a estrutura clássica de codificação qualitativa (QDA): categorias amplas, categorias intermediárias, códigos finos.

O modelo travou. Cada topic do vocabulário curado exigia simultaneamente quatro decisões — destino (domain ou code), natureza (projeto, assunto, área, atividade), parent na hierarquia, e área no topo. A carga cognitiva era proporcional ao número de topics (152) e cresceu exponencialmente quando se tentava aplicar regras consistentes a casos heterogêneos. Após semanas de tentativa, o modelo gerava mais perguntas do que respostas.

O diagnóstico explícito veio durante uma sessão de redesign: **o V3 estava forçando a mesma forma estrutural sobre dois tipos de objeto que não compartilham forma**. Projetos têm forma. Temas não.

## A virada conceitual — granularidade assimétrica

Um projeto de pesquisa para um cliente é uma unidade coerente. Sicredi tem cliente, período, equipe, entregáveis. As fases internas (descoberta, codificação, análise, síntese) só fazem sentido *dentro* do projeto Sicredi. Sicredi é o nível natural de identidade; as fases são estrutura interna, acessíveis por drill-down a partir do projeto.

Um tema de estudo é uma folha. Antropologia não tem fase, não tem cliente, não está dentro de nada. O nome "Studies" que tentou ser o pai de Antropologia no V3 era artificial — só existia porque o pipeline da rodada 1 jogou ali o que não tinha casa. Antropologia *é* o nível natural de identidade.

Forçar os dois no mesmo eixo hierárquico era a fonte da carga cognitiva. A solução foi abandonar a simetria: **cada `project_group` recebe um modo, não uma posição numa hierarquia única**.

Três modos:

- **`atômico`** — o group é a entidade. Sem estrutura interna relevante. Ex: Indrive Try, Heatmap (antes de virar sub), Caju.
- **`atômico+fases`** — o group é a entidade, mas tem estrutura interna acessível por drill-down. Os topics da rodada 2 viram subs internas. Ex: Sicredi (fases nomeadas), Dasa (sub-projetos `Dasa_X`), GT Mixed Analysis (Pre-GT, GT ativo).
- **`balde`** — o group não é entidade — é um saco no qual o pipeline despejou conversas que não tinham casa. As entidades reais são os topics primários da rodada 2, e o balde apenas os abriga temporariamente. Ex: Studies, Portfolio, Personal, Work and Jobs, Estatistica e Teoria.

Essa separação dissolveu o impasse. Cada decisão passou a ser uma única pergunta — *que modo este group tem?* — em vez de quatro perguntas simultâneas. A rodada 2, que parecia desperdiçada após o colapso do V3, foi reposicionada: pros baldes ela estava *criando entidades*; pros projetos ela estava *revelando estrutura interna*. Mesma operação semântica, papéis diferentes conforme o modo do group hospedeiro.

## Os quatro níveis e a leitura visual

A hierarquia final tem quatro níveis: `PG → sub_sub → sub → entidade`. A inversão visual (esquerda → direita) coincide com a granularidade conceitual:

```
PG → sub_sub → sub → entidade
↑                            ↑
fonte                    container
mais granular         mais agregador
```

Da esquerda pra direita: a origem bruta da conversa (PG), o nível mais fino (`sub_sub`, fragmentos próximos do conteúdo do chat), o cluster intermediário (`sub`, agrupamento por projeto ou tema), e o container final (`entidade`, agregador máximo).

A descoberta dessa correspondência entre granularidade conceitual e direção visual foi um insight tardio mas decisivo. Antes dele, o Sankey forward (PG na esquerda, entidade na direita) parecia "natural" porque acompanhava a ordem cronológica do pipeline (origem → destino), mas era cognitivamente confuso porque a granularidade visual contradizia a granularidade conceitual. Inverter a leitura — entidade à direita como destino agregador — alinhou os dois eixos.

## Iteração via overrides — o método em si

A categorização não é uma classificação fechada feita de uma vez. É um processo iterativo de overrides incrementais, cada um corrigindo um caso ou criando um agrupamento, com renderização imediata para validação visual.

Oito mecanismos de override foram desenvolvidos ao longo do trabalho, em ordem de complexidade:

1. **`entity_rename`** — merge de entidades (sucessão temporal ou guarda-chuva). Foi o primeiro a aparecer, motivado pelo caso TQSA → Observatorio: dois groups que cronologicamente eram o mesmo trabalho com nome diferente.
2. **`forced_sub`** — preserva a identidade de um group atômico mesmo quando ele é mergeado em outra entidade. Necessário porque atômicos puros não geram sub naturalmente.
3. **`topic_promote`** — promove um topic primário pra uma chain (entity, sub) específica, independente do group de origem. Útil quando um topic existe espalhado por múltiplos groups e merece uma entidade unificada.
4. **`topic_promote_subsub`** — variação do anterior pra três níveis (entity, sub, sub_sub), preservando tracking até o nível mais fino.
5. **`entity_parent`** — pós-processamento que demove uma entidade já consolidada a sub de outra, com seu sub atual descendo para sub_sub. Foi a maneira de criar agregadores sem refazer toda a derivação.
6. **`forced_chain`** — força uma cadeia hierárquica completa para um PG inteiro. Útil quando um PG precisa ser absorvido como nível profundo de uma chain específica.
7. **`conv_pg_override`** — corrige a categorização da rodada 1 para conversas individuais. Lida com leaks de multi-membership e miscategorizações.
8. **`conv_topic_override`** — sobrescreve o primary topic de uma conversa específica. Lida com erros de classificação na rodada 2 e permite roteamento via topic_promote.

A ordem em que esses mecanismos surgiram não foi planejada — cada um foi criado quando um caso real exigiu. O `entity_parent`, por exemplo, só surgiu quando o usuário quis que a entidade `Observatorio` (que já era resultado de um merge) virasse, por sua vez, sub de `More_Smiles`. Nenhum mecanismo anterior dava conta de demover uma entidade já consolidada — então o sexto mecanismo nasceu da necessidade.

Esse padrão — *introdução tardia de mecanismos conforme a necessidade real aparece* — é metodologicamente importante. Cada override é uma resposta a um caso específico do corpus, não uma estrutura imposta de cima. A complexidade do sistema cresce em proporção direta à complexidade dos dados, não além dela.

## O ritmo bloco-a-bloco

A iteração não foi feita em batch. Cada decisão seguiu o ritmo:

1. **Investigar** uma conversa ou grupo que aparecia "estranho" no Sankey
2. **Mostrar dados primeiro** — título, source, data, snippet do conteúdo, topics atribuídos
3. **Decidir** o destino baseado no que os dados revelam
4. **Aplicar** um ou dois overrides
5. **Renderizar** imediatamente
6. **Visualizar** o resultado no Sankey
7. **Continuar** pro próximo caso

Esse ritmo era inegociável. Tentativas de aplicar muitas mudanças simultaneamente sem render intermediário sempre se mostraram piores: erros se acumulam, contexto se perde, e fica difícil reverter quando algo dá errado. O ciclo curto força disciplina e mantém a categorização ancorada no que o diagrama efetivamente mostra, não no que se imagina que vai mostrar.

## O problema das órfãs — injeção como categoria visível

Ao final do trabalho com o nb 13 (~2.011 conversas categorizadas), restavam **1.257 conversas órfãs** — sem PG na rodada 1 e sem topic na rodada 2. Elas não apareciam no Sankey porque o modelo só processava conversas com entity definida.

A solução foi não filtrar e injetar. O nb 14 carrega todas as conversas `human_ai`, identifica as órfãs, e as injeta no dataframe como rows novas com `project_group = "Sem Projeto"`. O `entity_mode["Sem Projeto"] = "atômico"` faz com que todas as 1.257 virem uma entidade visível no Sankey. A partir dali, a dissecação procede do mesmo jeito que pros outros casos: investigar, decidir, aplicar override, renderizar.

A injeção tem uma propriedade epistemológica relevante: **ela torna o desconhecido visível**. O que antes era ausência (conversas não classificadas, fora do diagrama) vira presença (uma entidade gigante "Sem Projeto" que pesa visualmente no chart). Isso muda a relação do pesquisador com o corpus — não dá pra ignorar o que está visível.

A operacionalização da dissecação foi feita via tabela paginada (lotes de 15 conversas por vez) com título, snippet, data e link clicável pro chat original quando disponível. O pesquisador navega lote por lote, lê o conteúdo, e adiciona overrides nos dicts.

## O Sankey como instrumento epistêmico

A escolha do Sankey como visualização principal não é decorativa — é parte do método. Tabelas e listas dão a quem lê uma forma de inventário; o Sankey dá uma forma de **fluxo**. Cada conversa atravessa quatro colunas e converge num container, e isso permite ver simultaneamente:

- Quanto cada PG contribui pra cada entidade (peso das linhas)
- Quais entidades agregam muitas fontes (largura no destino)
- Quais conversas estão "vazando" pro lugar errado (linhas que cruzam visivelmente)
- Onde estão os clusters bem resolvidos (fluxos quase 1:1, sem cruzamentos)

A presença de cruzamentos visuais foi sistematicamente o gatilho pra investigar: se uma linha parece estar indo pra um lugar inesperado, o que aquela conversa contém? Mais de uma vez, a investigação revelou miscategorizações da rodada 1 que ninguém tinha percebido até então.

Limitações técnicas do Plotly Sankey (a biblioteca usada) impuseram restrições. O algoritmo `snap` reordena nós verticalmente para minimizar cruzamentos, mas isso ignora pinning explícito de ordem. O workaround documentado pela própria comunidade — criar phantom nodes invisíveis para anchorar colunas vazias (issue #3003) — foi aplicado e funciona razoavelmente. A limitação remanescente é que entidades com muitos fluxos pesados podem flutuar verticalmente independente do `PINNED_TOP` solicitado. Aceito como compromisso.

## A dimensão autoetnográfica

Não dá pra falar desse processo sem reconhecer que o pesquisador está categorizando o próprio corpus. Cada conversa que se está alocando é uma conversa que ele mesmo teve com uma AI em algum momento, sobre algum assunto que ele estava trabalhando. A categorização não é um ato de etnografia neutra sobre dados de outras pessoas — é uma forma de **arqueologia de si mesmo**.

Isso muda algumas coisas:

- A investigação de uma conversa específica frequentemente desencadeia memórias contextuais (ex: "ah, isso era pré-GT, eu estava preparando o roteiro de entrevistas usando os dados da Estapar como sandbox")
- Decisões de agrupamento refletem como o pesquisador *vê hoje* a relação entre projetos passados (ex: criar uma entidade "Freela" pra agrupar Indrive Try, Ernesto e Eduzz NPS reflete uma compreensão atual de "esses foram trabalhos freela", que pode não ter sido óbvia na época)
- Conversas sobre a natureza do próprio trabalho (ex: as 5 conversas Meiuca_PDI, sobre alinhamentos e PDI dentro da agência) recebem tratamento especial porque o pesquisador entende o contexto profissional que as gerou

A categorização produz, como subproduto, um mapa narrativo da trajetória profissional. Não é só inventário: é interpretação de uma vida de trabalho mediada por AI. O modelo de granularidade assimétrica é tecnicamente justificável, mas a ordem das entidades top-level (`PINNED_TOP`) é puramente narrativa — reflete uma decisão sobre o que merece estar visualmente em cima.

## A dissecação das órfãs — estratégia da menor plataforma primeiro

Depois da categorização inicial (nb 14) restavam 938 conversas órfãs reais (após filtrar 319 lixo estrutural: 179 Claude.ai vazias, 132 NotebookLM sem chat, 8 ChatGPT DALL-E placeholders). A abordagem óbvia — atacar em ordem cronológica ou por volume — se provou ineficiente. A alternativa que emergiu foi **começar pela plataforma com menos órfãs**, por dois motivos:

1. **Plataformas menores são alta densidade de comparative prompting.** DeepSeek (16), Perplexity (21), Gemini (31), Qwen (31) eram majoritariamente "vou testar essa AI também" sobre algo que já estava no ChatGPT ou Claude.ai. Fuzzy cross-platform (título + primeira user msg, threshold ≥75-80) revelou episódios inteiros onde a seed minor se ligava a 2-3 convs maiores ao mesmo tempo, matando múltiplas órfãs por decisão.

2. **Fechar plataformas gera momentum.** Ver "DeepSeek 100% fechado" → "Perplexity 100% fechado" produz uma percepção de progresso discreto que não aparece quando se diz "4% → 5% classificado". Momentum é importante porque a dissecação é longa e repetitiva — o pesquisador precisa sentir que está chegando em algum lugar.

A ordem real seguida foi `deepseek → perplexity → gemini → qwen → chatgpt → claude_ai`. A cada plataforma fechada, as restantes ficavam mais fáceis (menos ruído pra fuzzy matches).

Para o claude_ai, que tinha 200+ órfãs e nenhum par cross-platform restante, a estratégia mudou pra **recortes temporais por trimestre** (2024, 2025 Q1, Q2, Q3, Q4, 2026). Isso funciona porque conversas do mesmo trimestre tendem a pertencer ao mesmo episódio/projeto — a continuidade temporal é um proxy forte pra agrupamento.

## Descobertas não previstas durante a dissecação

A investigação individual revelou coisas que o título das conversas escondia completamente. Alguns casos ilustrativos:

- **O parser do ChatGPT não captura voice mode.** Conversas de voz aparecem no parquet como sequência de `[🖼 image]` placeholders sem texto útil — invisíveis pro fuzzy, falsamente "vazias". Só ao abrir o link original no ChatGPT apareciam transcrições de áudio com conteúdo denso. Foi criado um arquivo manual (`data/curated/chatgpt_voice_manual_content.md`) pra preservar o texto colado pelo pesquisador até que o parser seja corrigido.

- **Marlon of None blog/projeto nasceu numa voice mode session** (`698c9bf7`, fev/2026) — a conv de concepção do nome + escopo temático (markdown languages timeline, programação literária, Quarto, carreiras em T/Pi/Y), anterior às sessões de logo design do Gemini que já estavam classificadas. Só apareceu depois de 3 níveis de investigação cruzada.

- **Sub_subs novos emergiram de convs individuais**, não de planejamento a priori. Exemplos: `Anthropic Qualitative minus Qualia` (meta-comentário sobre estudo qualitativo da Anthropic), `Auto-baixo Contexto` (draft LinkedIn sobre Culture Map aplicado a LLMs), `Simulador de Mentes Sintéticas` (projeto autoral que estava disfarçado como "ética no design" em 5 convs espalhadas), `SAQP/TSQA` (framework de qualidade de survey criado pelo Marlon), `Fragment-Based CA / R-Q Analysis` (método que o pesquisador desenvolveu e depois descobriu que já tinha nome na literatura), `Designerly Way of Knowing` (série de blog posts sobre epistemologia do design com Donald Schön).

- **Títulos mentem sistematicamente.** `694e6d37` "Publicação de conteúdo UX" era na verdade planejamento de blog post sobre "Refinaria de Dados Qualitativos" conectando governança USP com ResearchOps. `69024e8e` "Lista de colunas Excel" tinha no meio o vocabulário `Clube_Plano`, `vl_acrl`, `Q10_-_Sentiment` — era preparação de planilha do Sentiment-Club (Smiles). `691fd50e` "Exibir gráfico no QMD" era pipeline de Data Wrangling pra WhatsApp Interaction (dados pessoais Marlon+namorada), não TQSA.

- **Falsos positivos do fuzzy são abundantes.** Clusters cross-platform gerados por similaridade ≥75 precisavam ser verificados *conv por conv* — entre 7 matches sugeridos, tipicamente 5 eram o episódio real e 2 eram coincidências de palavras. A regra virou **nunca aplicar cluster sem ler o conteúdo**.

## A propriedade epistemológica da investigação individual

Cada órfã que não cabia em nenhum cluster automático demandava leitura manual: título, primeira user msg, snippet de assistant, tamanho em msgs, timestamp. Com isso, o pesquisador entrou em contato com **o próprio arquivo de conversas passadas de uma forma que nenhuma visualização agregada permitiria**.

O efeito mais claro é o de *recall*: ler a primeira msg de uma conv de 2025-05 frequentemente trazia a lembrança do contexto real ("ah, isso era o fim do desk research da Sicredi, eu estava escrevendo o plano"). Esse recall tem dimensão metodológica: ele recupera contexto que o pipeline automático perdeu e permite classificações precisas que nenhuma similaridade estatística capturaria.

O efeito mais sutil é a *descoberta retrospectiva de padrões*. Algumas entidades top-level (ex: "Marlon of None", "Mentes Sintéticas", "Auto-análises") só emergiram porque a dissecação tornou visível um cluster temático que o pesquisador não tinha conscientemente organizado na época. A categorização se tornou, em parte, uma forma de **descobrir agrupamentos retroativamente** — não só classificar, mas ver padrões que só existem quando se olha o conjunto.

## O ritmo de fechamento — 90% mais rápido que os 10% finais

O progresso da dissecação não foi linear. As primeiras 600 órfãs foram relativamente fáceis (clusters cross-platform, heurísticas de título, episódios óbvios). As últimas ~150 foram mais difíceis — convs isoladas, sem par cross-platform, com títulos ambíguos. O custo cognitivo por decisão aumentou, e o tempo por conv também.

Isso é um padrão conhecido em qualquer processo de classificação manual, mas vale registrar: **os últimos 10% tomaram proporcionalmente mais tempo que os primeiros 80%**. A causa não é aumento de complexidade intrínseca dos casos, mas sim a combinação de (a) fadiga, (b) ausência das heurísticas baratas (cluster matching) e (c) maior proporção de convs que exigem criar sub_subs novos em vez de reutilizar existentes.

A estratégia pra mitigar isso foi *aceitar sub_subs mais genéricos no final* — ao invés de criar um sub_sub específico pra cada curiosidade isolada, agrupar várias sob `Curiosidades Gerais` com sub_subs concisos (`Tax Refund`, `Roma Antiga`, `Compound Interest`, `Baratas Casa`, `Comida Viagem`, etc). Não é a solução mais fiel, mas é operacionalmente viável e mantém o progresso.

## Estado atual

Ao final desta sessão longa de dissecação, o estado é:

- **864 das 938 órfãs reais classificadas (92%)**
- **74 restantes**, todas no claude_ai (plataforma com mais convs órfãs e sem pares cross-platform)
- **6 plataformas 100% fechadas**: DeepSeek, Perplexity, Gemini, Qwen, ChatGPT (incluindo voice mode manual), NotebookLM
- **Mais de 80 sub_subs novos criados** durante a dissecação, a maioria emergindo de conteúdo investigado individualmente, não de planejamento prévio
- **1 gap de parser identificado** (ChatGPT voice mode) com workaround manual em `data/curated/chatgpt_voice_manual_content.md`

## O que sobra, o que vem depois

Os 74 claude_ai restantes são o trabalho próximo, sem mais paralelismo cross-platform — exigem leitura individual ou agrupamento temporal.

O próximo passo natural depois de fechar as órfãs é a **codificação qualitativa propriamente dita** — atribuir códigos analíticos (estilo QDA) sobre as entidades estabilizadas. Isso é uma camada nova, separada da categorização, que vai usar o vocabulário de entidades como base e aplicar códigos transversais como "amostragem", "data-analysis", "framework-design", "troubleshooting-tooling", "escrita-acadêmica", etc. Essa camada foi conscientemente adiada — codificar antes de ter as entidades estáveis seria misturar inventário com análise.

A separação inventário/análise é talvez a lição metodológica mais durável desse processo. O que foi feito até aqui é inventário: organizar o corpus de forma que cada conversa tenha um lugar e cada lugar revele algo sobre a estrutura do trabalho. A análise vem depois.

## Lições do processo — olhar de cima

Sintetizando o que o processo todo ensinou:

1. **Simetria estrutural é inimiga de corpora heterogêneos.** Projetos e temas não compartilham forma — tentar forçá-los no mesmo eixo produz carga cognitiva exponencial. Granularidade assimétrica (modos diferentes por objeto) dissolve o impasse.

2. **Mecanismos surgem da necessidade, não do planejamento.** Os 8 overrides foram criados quando casos concretos exigiram, não antecipadamente. Tentar modelar tudo a priori prolongou o travamento do V3; aceitar o ritmo iterativo de "criar um mecanismo quando um caso exige" liberou o progresso.

3. **Visualização é instrumento, não ornamento.** O Sankey não só comunica resultados — ele *gera* investigação. Linhas cruzadas apontam pra miscategorizações que listas não mostram. A escolha do visual principal deve ser instrumental à descoberta, não apenas à apresentação.

4. **Dissecação individual revela o que agregados escondem.** Clustering automático cobre facilmente 60-70% do trabalho; os últimos 30-40% exigem leitura conv por conv, e essa leitura produz subprodutos valiosos (memória contextual, descoberta de padrões retroativos, identificação de gaps no parser).

5. **Mostrar dados antes de decidir é inegociável.** Tentativas de propor classificação só pelo título falharam repetidamente. O ritmo `investigar → mostrar → decidir → aplicar → renderizar` é lento mas é o único que produz resultados consistentes.

6. **Autoetnografia muda a natureza do inventário.** Categorizar o próprio arquivo não é neutro — é uma forma de releitura da trajetória profissional. As decisões de agrupamento refletem como o pesquisador *vê hoje* seu próprio trabalho, e isso é parte legítima do método (não ruído a ser eliminado).

7. **Momentum vale mais que pureza.** Fechar uma plataforma 100% antes de atacar a próxima gerou mais progresso real do que tentar aplicar o método "perfeito" em paralelo nas seis fontes. Metodologia robusta aceita trade-offs operacionais.
