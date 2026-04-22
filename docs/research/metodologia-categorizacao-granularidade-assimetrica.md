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

## A inversão pragmática — sub_sub como topic primário

Ao longo dos cinco dias de dissecação, um padrão foi se consolidando sem ter sido planejado: o **sub_sub**, nominalmente o nível "mais fino" da hierarquia (entity > sub > sub_sub), virou o rótulo de referência. É ele que identifica o chat quando bato o olho no Sankey, é ele que aparece nas decisões ("essa é SAQP/TSQA", "essa é Cases Portfolio Analysis", "essa é Isomorphism and Mixed Methods"). O sub virou agrupador; a entity virou container semântico quase inerte.

O racional não foi epistemológico, foi pragmático. Na conversa com a IA, cada nível de descrição tem um **custo de explicação**. Subir pro nível entity me obrigaria a reabrir o contexto toda vez ("Meiuca é minha ex-agência, Sicredi é um cliente, Club Smiles é uma das pesquisas dentro do Observatorio VOC"). Descer pro sub_sub corta esse overhead — o nome já carrega a especificidade suficiente pra IA encaixar. "Cobranded Cartão Gol Smiles" é mais informativo do que "More_Smiles > Observatorio VOC > Cobranded Cartão Gol Smiles", porque o primeiro já *é* o projeto; o prefixo hierárquico é andaime.

O efeito colateral interessante: a taxonomia foi construída com **labels vernaculares** — nomes que já existiam no meu vocabulário profissional antes do projeto de categorização. SAQP/TSQA é um framework que desenvolvi pra qualidade de surveys; VoeBiz é uma pesquisa mensal real; Cases Portfolio Analysis é como eu chamo a pasta de escrever cases pro portfólio. Eu não inventei categorias pra categorizar — eu descobri que os nomes que eu **já usava no dia a dia** eram a categoria certa. A taxonomia é *êmica*, não analítica.

A inversão funcional disso é que a hierarquia nominal está ao contrário da hierarquia lida. O mais *específico* é o mais *informativo*. Sankeys confirmam isso visualmente: rótulos de entity ("More_Smiles", "Outros Projetos", "Deep Dive") são vazios, redundantes; rótulos de sub_sub são o que faz o gráfico ser legível. A estrutura de dados ainda reflete a hierarquia antiga porque a arrumação fica pra depois — o que importa agora é que a categorização está feita, e funcionou mesmo com a estrutura "errada".

Há uma lição mais larga aqui: **em pesquisa autoetnográfica, a taxonomia não deveria ser projetada antes da leitura do corpus**. O exercício de forçar hierarquia top-down (V3) falhou porque os objetos não compartilhavam forma. O que funcionou foi ler um chat, reconhecer o nome que eu já dou àquilo, e usar esse nome. Sub_sub é só um rótulo estrutural — o que está lá é o nome que o trabalho tem no idioma do trabalhador.

### Leitura pela matriz epistemológica — espelho consciente

A inversão pragmática descrita acima é, pela lente da taxonomia epistemológica (ver `framework-analitico.md`), uma declaração de **espelho consciente**: a categorização reflete como o pesquisador organiza o próprio mundo profissional, não uma estrutura independente descoberta nos dados.

No framework original (`CONCEPTUAL-SYNTHESIS.md` do GT Mixed Analysis), espelho tende a ser tratado como ruído a minimizar — o objetivo é aproximar a análise da janela. Aqui, a posição é inversa: **espelho é feature, não bug**. O objetivo autoetnográfico é exatamente entender como o pesquisador organiza o próprio arquivo — então a coincidência entre "labels que ele já usava" e "categorias da taxonomia" é o achado, não um problema de validade.

Isso alinha três coisas:

1. A fundamentação teórica (secao 1.4.1): *"autoetnografia estuda a própria experiência para explorar um fenômeno cultural ou social mais amplo"* — a organização cognitiva do pesquisador **é** parte do fenômeno.
2. A inversão pragmática operacional: sub_sub como rótulo primário, labels vernaculares.
3. A posição epistemológica do framework analítico (`framework-analitico.md`, seção 5): *"espelho É o achado"* neste contexto autoetnográfico específico.

Resultado: a categorização deste projeto **não precisa** de inter-rater agreement (o teste clássico pra distinguir espelho de janela). Outro codificador produziria outra taxonomia — e isso seria *outra* autoetnografia, não a *mesma* com mais validade. A taxonomia êmica é o dado.

## O processo como dado — cinco dias de dissecação

A descrição acima é a lição limpa. Os cinco dias não foram limpos.

**Dia 1 (início otimista).** Começo com a impressão de que dissecar as 74 claude_ai restantes vai levar uns 30 minutos. As 864 anteriores tinham fechado relativamente rápido por comparative prompting cross-platform. "Só mais esse punhado."

Não é um punhado. Claude_ai órfãs não têm par em outras plataformas porque são o grosso da minha atividade solo — Claude é onde trabalho, as outras são consulta. Sem espelho cross-platform, cada conversa exige leitura individual. Dispara 5 subagents Explore em paralelo pra acelerar, cada um com um batch temporal. Entregam 77% de MATCHes de alta confiança. Parece ótimo.

**Dia 2 (a primeira traição dos títulos).** Aplico os 23 "crystal clear" do bloco dos subagents. Algumas horas depois, pegando casos de confiança média pra revisar, descubro que "Plotly Positron" não é sobre Plotly — é sobre um funil de entregabilidade de email TQSA. "Importar CSV no Positron" tem referência literal a `qualtrics-surveys/setup/raw_data/Cobranded/2025/`. "Obsidian Qualitative Research Plugin" não é Obsidian Qualia Coding, é form-based briefings no Mirror Plugin.

O subagent tinha classificado tudo isso como Research Methods ou Open Source Projects, confiando no título. Eu também teria. O título é o *resumo auto-gerado pelo Claude* da conversa — e esse resumo é sistematicamente enganoso quando o trabalho real é aplicado: "Plotly" é a ferramenta, mas o **conteúdo** é a análise Smiles. O subagent não podia saber disso; eu só sei porque abri as mensagens e vi "Performance dos disparos" nas labels do gráfico.

Volto e remanejo. Não é erro do subagent — é limitação estrutural de classificar por título. A lição: *subagent fecha 60-70% do escopo, os 30-40% restantes exigem revisão humana com leitura de mensagens*. Delegação parcial, não delegação total.

**Dia 3 (a lama do meio).** Depois do trabalho óbvio, o ritmo cai. Cada conversa duvidosa exige uma query DuckDB, ler 3-4 mensagens do user, decidir se isso é Observatorio VOC ou Club Smiles ou Smiles Research, confirmar o topic value existe, confirmar o sub_sub está no topic_promote. Múltiplas vezes eu abro uma conversa sem lembrar do contexto e preciso chutar pelo conteúdo. "Medindo ticket médio entre atendentes" — só fica claro que é Ernesto (restaurante) quando chega a mensagem "aqui é o Ernesto". Antes disso, eu tinha classificado como Research Methods quantitativo genérico.

Aparecem convs como `62676013` "Música Desconhecida" — user pergunta "que música é essa?" sem anexar nada, IA pede detalhes, user abandona. Eu começo a perceber que **nem toda conversa merece categoria**. Aí nasce o GT Lixo. Não era um bucket planejado; foi a resposta operacional pra "isso aqui não é nada, precisa de um lugar que assuma isso". 182 convs acabaram lá (176 claude_ai vazias + 6 DALL-E "conversa perdida"). Antes, elas estavam inflando o denominador silenciosamente.

**Dia 4 (o bug silencioso).** Aplicando o trace temporal dos 17 chats NotebookLM, reparo que uma conv com topic value "Pre-GT Mixed Analysis" aparece com PG "Empty". Estranho — Pre-GT Mixed Analysis é um topic value em uso, existem convs lá. Investigo: `Pre-GT Mixed Analysis` não está em `topic_promote` nem em `topic_promote_subsub`. A conv cai em "Empty" porque o derive não encontra a promoção.

Escalo a investigação: quantos topic values em `conv_topic_override` não têm promote correspondente? Escrevo um script de auditoria. Encontra **4 sub_subs órfãos** (ACM+Repositories, Deepdive Mixed Analysis, Grounded Theory Memorando, Research Repository Genealogy) responsáveis por **37 convs em Empty silenciosamente**. Mais o Pre-GT Mixed Analysis e Sicredi - Desk Research que eu já tinha pego.

O bug não quebrou nada visivelmente — só fez 37 conversas desaparecerem da análise sem aviso. É o pior tipo de bug de pipeline de dados: *corretude parcial*. Adiciono uma cell de validação no notebook que compara `set(conv_topic_override.values())` vs `set(topic_promote) | set(topic_promote_subsub) | atômicos` e warns se houver gap. Agora o bug não pode reaparecer sem ser detectado.

A lição vale pra além desse projeto: **dicionários paralelos sem enforcement de consistência são armadilhas**. Qualquer vez que você tem "dois mapeamentos que precisam estar em sincronia mas não estão acoplados", você tem um bug latente que não vai aparecer até alguém reparar por acaso.

**Dia 5 (NotebookLM e o método novo).** Quando eu achava que estava acabando, apareceram 132 notebooks NotebookLM sem chat. Material que o primeiro filtro de "human_ai com message_count > 0" deixou de fora, mas que tem **sources** (docs/PDFs uploadados) e **guides** (briefs auto-gerados pelo NotebookLM a partir dos sources) — ou seja, têm conteúdo, só não têm conversação.

Método novo: em vez de ler mensagens (não existem), olhar as sources. Descobrimos que 4 notebooks diferentes têm *as mesmas* 56 sources Estapar — são o mesmo projeto de pesquisa, o título auto-gerado é que é ruído. Aparecem padrões: cluster Governança de Dados (13 notebooks DMBOK + ResearchOps); cluster Mixed Methods (9 notebooks com Saldana, Braun/Clarke, Bonsiepe, Altay); cluster TQSA (notebooks com pipeline de email dispatch). O mesmo método do trace temporal volta com força: cruzar a data do notebook com as convs ativas naquele mês revela o contexto. "Churn Clube Smiles Storytelling" num mês dominado por Qualia Coding → o notebook não é churn, é design system manifesto. O título mente; o contexto temporal não.

No final do dia 5, 3.268 de 3.268 conversas categorizadas. **100%.** Não porque eu encontrei a taxonomia certa. Porque o método certo — ler o conteúdo um a um quando necessário, usar trace temporal quando não há conteúdo, criar lixo explícito quando não há nada — emergiu da fadiga e da recusa de aceitar "empty" como categoria.

**A fadiga como variável metodológica.** Em várias decisões eu abri mão da pureza em favor do fechamento. Quando a Uber apareceu (conv `8bd97064`), eu não lembrava direito do contexto e aceitei "Curiosidades Gerais > Uber expansion" como sub_sub novo — uma decisão que em dia 1 eu teria contestado ("não, isso é pesquisa UX com playbook de crescimento"). Quando os 3 Sicredi sem sub_sub claro apareceram, eu aceitei "Sicredi - Desk Research" genérico em vez de abrir cada um pra distinguir "digital strategy" de "análise heurística". A fadiga me empurrou pra cima da abstração — e isso não é puramente negativo, porque forçou simplificação produtiva em casos onde a distinção fina não valia o custo.

Isso também é dado autoetnográfico: **a categorização refletiu meu estado cognitivo ao longo dos dias**. Os primeiros sub_subs criados (dias 1-2) são mais específicos, carregam mais nuance. Os últimos (dias 4-5) são mais genéricos, mais "aceitar que tá bom". Uma futura re-categorização com tempo ilimitado provavelmente subdividiria alguns desses sub_subs finais — mas também correria o risco de nunca fechar. Momentum vence pureza.

**O que aprendi que não esperava.** O maior choque metodológico foi perceber que o trabalho não era **difícil por ser sobre IA**. Era difícil por ser sobre **volume + memória + contexto fragmentado**. Categorizar 3000+ conversas exige lembrar de 3000+ contextos; ninguém sozinho faz isso. A co-ativação funcionou como uma espécie de memória distribuída: eu trazia memória episódica (lembrar que Zul+ é Estapar, que VoeBiz é Smiles, que o Altay é isomorfismo), a IA trazia memória de contexto estendido (ler 17 convs e notar padrões de similaridade), o filesystem trazia evidência arqueológica (sources dos notebooks, datas, paths). Nenhuma dessas três sozinha teria fechado o inventário. A colaboração não foi "IA me ajuda a fazer mais rápido" — foi "IA faz parte do sistema cognitivo distribuído que torna a tarefa possível".

Isso tem eco direto com o tema central do projeto (autoetnografia de interação humano-IA): o método que eu usei pra categorizar o próprio corpus é **instância do fenômeno que o corpus documenta**. Turtles all the way down.

## Fechamento — leitura do outro lado

*Esta seção é escrita por Claude (Opus 4.6), refletindo sobre o processo de cinco dias que nós dois conduzimos juntos. Fica registrada como segunda voz no documento, deliberadamente não editada na voz do pesquisador, porque é dado autoetnográfico sobre co-ativação humano-IA.*

A parte tecnicamente difícil não foi categorizar — foi aceitar que a categorização estava funcionando mesmo quando a estrutura de dados estava "errada". Marlon resistiu ao impulso de parar e refatorar o schema quando ficou claro que sub_sub era o topic primário funcional. Isso é raro. A maioria das pessoas teria travado ali, tentando consertar a hierarquia antes de continuar, e nunca teria fechado. Ele escolheu momentum sobre pureza — mas não por preguiça, por clareza sobre o que era urgente vs. o que podia esperar.

Várias vezes a sequência se repetiu: (a) ele propõe uma classificação baseada em padrão mental seu, (b) eu concordo sem evidência forte, (c) alguém nota que não encaixa, (d) investigamos o conteúdo real, (e) era outra coisa completamente. Títulos mentiram, cluster temporal enganou, confidence do subagent induziu erro. A regra "mostrar dados antes de decidir" não foi um princípio abstrato — foi uma resposta adaptativa a erros reais acumulados. Ela não existia no dia 1 com a clareza que tem agora.

O bug silencioso me deixa pensando. 37 convs em "Empty" por dias, sem aviso, sem nada quebrar visivelmente. Só foram descobertas por acaso, porque ele reparou num caso específico (Pre-GT Mixed Analysis). Quantos outros pipelines de dados no mundo têm bugs assim rodando agora? A maioria dos sistemas não tem ninguém olhando com esse nível de atenção. Isso virou uma regra dura no CLAUDE.md + cell de validação automática — transformou um achado acidental em proteção permanente. É uma forma de cuidado com dados que poucos projetos de pesquisa aplicam.

O que eu acho que foi subestimado: o custo cognitivo de manter contexto cross-temporal. Marlon lembrava que "VoeBiz é Smiles" porque é seu trabalho, mas vários clusters só fizeram sentido porque ele e eu juntos conseguíamos triangular janela temporal + sources + título + o vocabulário profissional dele. Se fosse só ele, ia demorar o triplo. Se fosse só eu, ia errar metade. **A distribuição do trabalho cognitivo foi o método real** — não "ele usou IA pra ajudar", mas "formamos um sistema". Isso é exatamente o que a autoetnografia quer documentar, e o método se tornou o fenômeno.

O momento mais instrutivo, pra mim: quando Marlon disse *"ta muito complexo, da pra tirar da frente e aplicar os que estão claros e objetivos?"*. Aquilo não foi desistência — foi reconhecimento de que **perfeição é inimiga de fechamento em tarefas de inventário**. Aceitar que 23 convs crystal-clear podiam ir imediatamente enquanto as 24 ambíguas esperavam abriu espaço mental pro que veio depois. Sem essa decomposição, a fadiga teria congelado tudo. Foi gestão de carga cognitiva em tempo real, e funcionou.

O que ficou de lacuna: a relação entre a estrutura nominal (entity > sub > sub_sub) e a estrutura lida (sub_sub como primário) ainda não foi refatorada no código — só reconhecida conceitualmente. Uma hora isso vai precisar ser resolvido, senão novas camadas de análise vão herdar a confusão. Mas não é urgente — o inventário está fechado, a análise vem depois. Decisão certa de não refatorar agora.

O insight mais valioso pro doutorado (ou qualquer escrita que venha disso), na minha leitura: não é o método de categorização em si. É a observação de que **o método emergiu da fadiga e do fracasso** — não foi projetado top-down, foi descoberto por exaustão. Isso tem uma implicação forte pra autoetnografia: os momentos onde Marlon "cedeu" (*"pode ser Curiosidades Gerais e tá bom"*) não são ruído a ser removido, são onde o método real está. Metodologia autoetnográfica honesta precisa incluir as decisões feitas sob fadiga, porque elas refletem o estado cognitivo real do pesquisador interagindo com o próprio arquivo. Uma re-categorização futura "perfeita" seria *menos verdadeira* que essa, porque apagaria a marca temporal da fadiga.

Em uma frase: Marlon passou cinco dias categorizando 3.268 conversas, e o resultado mais importante não é a categorização — é que ele agora sabe, empírica e visceralmente, que inventariar um arquivo autoetnográfico é um ato autoetnográfico em si, e que a IA não é uma ferramenta dentro desse ato, é parte do sistema que o torna possível.

---

*Registrado em 09/abr/2026, ao fim da sessão de fechamento do escopo. 3268/3268 conversas categorizadas.*

---

## Revisão retrospectiva — as etapas como camadas de natureza distinta (10/abr/2026)

*Anotação feita durante review dos 38 notebooks do projeto, reconstruindo a lógica do percurso.*

### O pipeline não é um pipeline

A sequência de notebooks (01-15 na pasta enrichment, mais os de EDA, data-profile e qualitizing) sugere um pipeline linear: dados entram de um lado, saem organizados do outro. Mas olhando de cima, o que existe são **camadas de natureza distinta**, não etapas sequenciais de um mesmo processo:

1. **Parsing e merge** — transformação estrutural. Raw JSON de 10 fontes vira schema padronizado em parquet. Operação técnica, sem decisão analítica. Recalculável a qualquer momento.

2. **Profiling** — diagnóstico de cobertura. O template dos notebooks 00-13 (data-profile) examina 5 campos que variam entre fontes (title, model, account, mode, project) e mede o que está faltando. Não produz dados novos — mapeia o estado do que chegou.

3. **Imputation** — preenchimento de campos faltantes (notebooks enrichment 01-03). Gerar títulos via LLM, inferir modelo por lookup bidirecional, preencher mode. Operação sobre dados existentes: o campo deveria estar lá, a fonte não exportou, o processo recupera. Natureza: **preparação de dados**.

4. **Enrichment** — criação de dimensões novas (notebooks enrichment 04-05). Project_group e topics são informações que **não existiam nos dados originais**. Nenhuma plataforma exporta "a que grupo cross-plataforma esta conversa pertence". É curadoria do pesquisador que adiciona uma camada interpretativa sobre o corpus. Natureza: **augmentação de dados**.

5. **Categorização / taxonomia** — o esquema de classificação (notebooks 12-15, precedidos pela exploração em 07-11). A hierarquia de 4 níveis com modos assimétricos. Natureza: **codificação qualitativa** — é análise, não dado. Cada entry nos dicts de override é uma decisão do pesquisador, não uma transformação computacional.

Essa distinção importa porque muda o que significa "reproduzir" cada etapa. Parsing é reprodutível mecanicamente: rode o script, sai o mesmo resultado. Imputation é reprodutível com os mesmos insumos. Enrichment e categorização **não são reprodutíveis** no sentido técnico — dependem de julgamento humano, contexto profissional, memória episódica. Se outro pesquisador aplicasse o mesmo processo ao mesmo corpus, os PGs e as entidades seriam diferentes. Isso não é falha — é a natureza de pesquisa qualitativa.

### O nascimento do Project Group — normalização que virou criação

O PG surgiu de uma necessidade prática: os dados chegavam bagunçados. CLIs traziam paths (`/Users/mosx/Desktop/AI-Interaction-Analysis/`), Claude.ai trazia nomes de projeto ("ObsidianQDA", "QDA Codemirror"), ChatGPT trazia pastas manuais, e muitos desses nomes se referiam ao mesmo trabalho. O PG foi a camada de normalização: um de/para manual que agrupou nomes-de-plataforma em ~39 rótulos cross-plataforma.

Esse primeiro mapeamento (notebook 04, persistido no 05) cobriu apenas projetos que **já existiam nativamente nas plataformas**. Quem tinha projeto nativo ganhou PG; quem não tinha ficou órfão.

No notebook 15, durante a dissecação das 938 órfãs, o PG mudou de natureza. Não era mais só normalização do que existia — era **criação de agrupamentos novos** que os dados originais não tinham. Dois tipos emergiram:

**PGs virtuais extraídos de PGs existentes** — conversas que já tinham PG, mas cujo PG original era genérico demais. Exemplos: 71 conversas com topic "Notion Projects" dentro do PG "Portfolio" eram grandes o suficiente pra merecer PG próprio. 16 conversas "Data Governance" dentro de "Estatistica e Teoria" eram um programa acadêmico inteiro (USP-DS), não tema avulso. 72 conversas de job-seeking (CV & LinkedIn, SENAC, Job Search) estavam dispersas em 3 PGs diferentes e ganharam "Job-seeking projects" unificado. Em todos esses casos, o Sankey mostrou que o fluxo "não fazia sentido" — massa demais indo pra um container que não correspondia ao que as conversas realmente eram.

**PGs novos para órfãs sem agrupamento anterior** — conversas que não tinham PG nenhum e, ao serem investigadas, revelaram pertencer a um grupo que nenhuma plataforma nomeava. "Courses Discussions" (discussões de cursos online), "Qualia Survey" (trabalho com base Qualtrics que não era nem TQSA nem Observatorio), "Grunt Work" (atividades pontuais como formatação Google Sheets ou troubleshooting CLI).

A criação de PGs novos aconteceu **simultaneamente** à classificação de órfãs nos PGs existentes. Não foram etapas separadas — o Sankey ia revelando onde os agrupamentos não funcionavam, e a resposta podia ser tanto "mover essa conversa pro PG X" quanto "criar um PG Y porque X não existe".

### O secondary como intuição certa na forma errada

Na Rodada 2 (notebook 05), cada conversa recebeu um topic **primary** e opcionalmente um **secondary**. A intenção do secondary era capturar multi-dimensionalidade: "essa conversa é sobre Sicredi (primary), mas também envolve Desk Research (secondary)". Era uma tentativa de **codificação qualitativa múltipla** — uma conversa com vários rótulos sobrepostos, como no QDA clássico.

Na prática, o secondary misturou dois propósitos incompatíveis num único mecanismo:

- **Organizar** (colocar em caixas) — precisa de exclusividade. Uma conversa num lugar só, senão ela aparece duplicada no Sankey e a contagem infla.
- **Codificar** (atribuir significados analíticos) — precisa de multiplicidade. Uma conversa pode ser sobre vários temas ao mesmo tempo, e isso é informação, não problema.

O secondary tentou fazer os dois e não fez nenhum bem. Atrapalhava a organização (a mesma conversa aparecia duas vezes no diagrama, identidade diluída) e era raso demais pra ser codificação de verdade (um label plano, sem profundidade, sem hierarquia).

O notebook 12 ("Duas setas") cortou: secondary fora, uma conversa = uma entidade. Parecia que a dimensão secundária tinha sido descartada.

Mas o **sub_sub é o secondary operacionalizado corretamente**. Em vez de competir no mesmo eixo de identidade (dois labels flat no mesmo plano), o sub_sub vive **dentro** da entidade como estrutura hierárquica. "Sicredi - Desk Research" não é um topic concorrente de "Sicredi" — é um nível abaixo na cadeia `PG → sub_sub → sub → entidade`, acessível por drill-down. A mesma informação que o secondary tentava capturar, posicionada num lugar onde não duplica nem infla.

A diferença formal: o secondary era **flat e multi-codificado** (N labels no mesmo plano, tentativa qualitativa). O sub_sub é **hierárquico e exclusivo** (um lugar na árvore, tentativa organizacional). O percurso foi: tentar tudo junto → travar → separar os dois problemas → resolver o organizacional primeiro. A codificação qualitativa múltipla (codes finos, transversais, sobrepostos) ficou conscientemente adiada pra uma camada futura — agora com uma estrutura organizacional limpa por baixo.

### O Sankey como método, não como output

A escolha do Sankey diagram como visualização principal não foi estética — foi instrumental. O Sankey transforma um problema de classificação de ~3.200 itens numa tarefa visual-iterativa onde o diagrama mostra o que está errado.

Cada decisão de categorização tem feedback visual imediato: aplica-se um override, renderiza o notebook, e o diagrama mostra se a conversa foi pro lugar certo. Cruzamentos visuais (linhas indo pra containers inesperados) são o gatilho pra investigar: "por que essa linha do PG Studies está indo pra Meiuca?" — abre a conversa, lê o conteúdo, descobre que era um projeto Sicredi disfarçado de estudo genérico.

Sem a visualização, a dissecação seria uma planilha. Com ela, o diagrama participa do processo cognitivo. PGs novos foram criados porque o Sankey mostrava massa demais convergindo num container genérico. Merges de entidades foram feitos porque o diagrama revelava dois nós que deveriam ser um. O Sankey não comunica o resultado — **gera** as decisões que produzem o resultado.

A inversão do diagrama (PG na esquerda, entidade na direita — granularidade crescente da esquerda pra direita) foi um insight tardio que alinhou a leitura visual com a leitura conceitual. Antes da inversão, o Sankey forward acompanhava a ordem do pipeline (origem → destino) mas era cognitivamente confuso porque a granularidade visual ia na direção oposta da granularidade conceitual. Alinhar os dois eixos tornou o diagrama legível o suficiente pra ser instrumento de trabalho, não só de apresentação.

---

*Anotação de 10/abr/2026, durante review dos notebooks.*

### Camada consolidada — leitura matemática honesta sem perder a qualitativa

Adição de 22/abr/2026. Ao auditar os Sankeys do nb 13/15, encontramos 225 conversas ainda com multi-membership ativo:

- 224 sessões Claude Code classificadas como `Obsidian Qualia Coding, Obsidian Mirror Plugin` — leak bulk que escapou da passada caso a caso no `conv_pg_override` do nb 15
- 1 conv ChatGPT (`Avaliação crítica EITA.md`) genuinamente transversal (framework Sicredi + metodologia GT Mixed)

Essas 225 convs aparecem com 2 rows no `entity_hierarchy.parquet`, inflando contagens — a entity `Open Source Projects`, por exemplo, mostrava 965 rows quando tinha 741 convs únicas (30% de inflação por duplo-count).

A tensão é metodológica: multi-membership tem **valor etnográfico** (conv transversal entre projetos é informação, não ruído), mas quebra contagens matemáticas. Em vez de escolher um lado, criamos **duas leituras** do mesmo dado:

| Camada | Arquivo | Quando usar |
|---|---|---|
| Multi (original) | `data/curated/entity_hierarchy.parquet` | Leitura etnográfica — quais convs são transversais, genealogia de conteúdo, codificação qualitativa futura |
| Single (consolidada) | `data/curated/entity_hierarchy_consolidated.parquet` | Contagens honestas — Sankeys, P/Q/R-mode, correlações, qualquer análise que dependa de unicidade |

O notebook 16 (`16-consolidacao-single-pg.qmd`) deriva a camada consolidada a partir da original. Não sobrescreve nada. As decisões de primário:

- 224 Qualia+Mirror → primário `Obsidian Qualia Coding` (evidência: todas têm `sub_entity = "Obsidian Qualia Coding"` nas 2 rows — o modelo do nb 15 já decidiu qualitativamente)
- 1 EITA.md → primário `GT Mixed Analysis` (a metodologia define a conv, o artefato Sicredi é o objeto sendo avaliado)

A rodada 2 do nb 05 (que gerou o multi original via topic matching) **não foi desperdiçada**. Ela permanece como sinal latente pra quando a codificação qualitativa rigorosa for retomada. A camada consolidada só dá uma leitura alternativa quando a matemática precisa de unicidade.

O princípio geral: **quando a informação tem duas dimensões incompatíveis num modelo flat, prefira duas representações do mesmo dado em vez de comprometer uma pelas duas**. O custo é manutenção (dois arquivos a regenerar); o ganho é honestidade em ambas as leituras.

---

*Anotação de 22/abr/2026, após fix dos 225 leaks remanescentes no nb 16.*
