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

## O que sobra, o que vem depois

O trabalho não está concluído. Restam ~600+ conversas órfãs por dissecar, leaks residuais de multi-membership a corrigir, e decisões sobre alguns clusters intermediários ainda em aberto. O método está estabilizado, mas o corpus continua sendo trabalhado.

O próximo passo natural é a **codificação qualitativa propriamente dita** — atribuir códigos analíticos (estilo QDA) sobre as entidades estabilizadas. Isso é uma camada nova, separada da categorização, que vai usar o vocabulário de entidades como base e aplicar códigos transversais como "amostragem", "data-analysis", "framework-design", "troubleshooting-tooling", "escrita-acadêmica", etc. Essa camada foi conscientemente adiada — codificar antes de ter as entidades estáveis seria misturar inventário com análise.

A separação inventário/análise é talvez a lição metodológica mais durável desse processo. O que foi feito até aqui é inventário: organizar o corpus de forma que cada conversa tenha um lugar e cada lugar revele algo sobre a estrutura do trabalho. A análise vem depois.
