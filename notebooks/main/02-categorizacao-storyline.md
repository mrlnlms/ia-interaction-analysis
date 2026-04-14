# 02-categorizacao — storyline (rascunho)

> Narrativa da categorização do dataset, em 1ª pessoa, baseada nos chats (`~/.claude/projects/`), commits git e docs. Escrita bloco a bloco, validada frase a frase.
>
> Período coberto: 1/abr/2026 (project_groups rodada 1) → 10/abr/2026 (entity_hierarchy + sankeys).
>
> Divisor padronização ↔ categorização: o gesto do 1/abr 11h47, registrado no `01-padronizacao-storyline.md` (bloco 6). O template expõe o gap; o link aponta pra enrichment. Daí em diante, tudo é construído em cima do dado bruto — não mais transcrição, mas interpretação.

## 1. Project_group rodada 1 (1/abr 13h53 → 17h21 BRT)

Logo depois do prompt de handoff do bloco 6 do 01-padronizacao, a sessão `aabdc70e` abriu com tudo puxado do commit anterior. **13h59**: *"nossa velho vc já vomitou um milhão de coisa la.. aff.. nao da tempo de acompnhar.. vamos por partes, devagar.. segura a mão ai.. salva esse como backup e vamos começar de novo"*.

A primeira discussão foi sobre o que tinha no export. **14h08**: *"existem, mas o export nao diz qual conversa pertence a qual projeto. Para recuperar essa informacao, foi feito um processo manual: entrar em cada projeto na interface web, copiar os titulos das conversas, e usar um LLM para encontrar o conversation_..."*. A linkagem chat ↔ projeto do Claude.ai **não vem no export oficial** — foi reconstruída via inspeção manual. O ChatGPT veio mais direto (tem `project_id` explícito). Mas os nomes dos projetos no Claude.ai e no ChatGPT **eram eles mesmos uma bagunça de nomenclatura**: o mesmo projeto em duas plataformas tinha nomes diferentes, alguns projetos tinham versões numeradas, outros descriam fases.

**14h18**: *"O próximo passo seriam duas coisas possíveis. A primeira é olhar para um dos documentos, que acho que está em docs, que fez acho que um levantamento de chats por linhagem algorítmica.. acho que lá já foi registrado os que ele acertou"*. Havia trabalho prévio de linhagem (feito antes do projeto canônico), mas: **14h21**: *"Então, esses docs nos serviriam no final, quem sabe refazer a análise de forma mas robusta e fechar sabe? Mas agora acho que valeria colocar no notebook que vamos seguir por esse caminho e eu te falo como acho que eles se agrupam"*.

Escolha: **agrupar manualmente, um a um, começando pelo Claude.ai**. O algoritmo vinha depois, se viesse.

A partir das **14h32**, começou a sequência — ditando de memória, grupo por grupo:

- *"Hp Final Vamo Ve, My projects, Projects (2025 and OpenSource), HP, Me, myself and I > My Projects"*
- *"MirrorNotes, Mirror Templates Plugin, Mirror Plugin Consolidate, Mirror Notes 2 > Obsidian Mirror Plugin"*
- *"DataLab UX/Frontend, DataLab > DataLab"*
- *"Sicredi - Projeto, Sicredi Overview, Sicredi - Review do Review > Sicredi"*
- *"Total Survey Quality Assessment (TSQA) V1, Survey Quality, Survey Quality - Project Consolidation, Power Analysis - Trilha de Engajamento (Smiles) > TQSA"*
- *"Club Smiles - Analise Qualitativa, Club, beneficios, club-sintese, Club Questions, Q4, NLP > Club Smiles"*
- *"Observatório Compilation, Observatório (Content) > Observatorio"*
- *"DS02 - Estatística, Cientistica > Estatistica e Teoria"* (criado aqui — **15h04**: *"Isomorfismo > Estatistica, que quero renomear para Estatistica e Teoria"*)
- *"Transcript-Analyzer Project, Perfils, Qualia V3, Qualia Framework > Qualia Core (+transcript)"*
- *"ObsidianQDA, QDA Codemirror, Qualitative Plugin Code Consolidation > Obsidian Qualia Coding"*
- *"QDA, coderrr > Estapar"*
- *"todo o restante > GT Mixed Analysis"*

O Claude.ai fechou em alguns minutos. **15h12**: *"organiza a tabela agrupando os itens entre os project group"*. **15h15**: *"Legal, agora vamos fazer uma tabela consolidada dos project group resultante. Acho que seria legal puxar as daatas de inicio e fim com base nas conversas mais novas e mais antigas pra denterminar um range para os projetos, e depois montar uma visualizar"*. Cada project_group ganhou range temporal.

**15h24**: *"otimo, agora vamos fazer o exato mesmo processo pro gpt, igual o claude"*. Segunda rodada, mesmo ritmo:

- *"Onboarding Smiles > Onboarding Smiles"*
- *"DESIGN ETHICS > Studies"*
- *"Portfolio > My Projects"*
- *"Transcript-Analyzer > Qualia (+transcript)"*
- *"Heatmaps & Cartography > Heatmap"*
- *"Sicredi - Redesign do Canais Digitais > Sicredi"*
- *"Eduzz - NPS 2024 > Eduzz NPS"*
- *"Print - Service Design > Print Meiuca"*
- *"Dasa > Dasa"*
- *"Codificador > Estapar"*, *"coderrr > Estapar e Mixed analysis"*
- *"MOSx QDA CodeMirror, MOSx QDA New > Obsidian Qualia Coding"*

Apareceram os **multi-membership** — projetos em que um chat pertencia a dois grupos simultaneamente. **15h52**: *"My Project > Sicredi + GT Mixed analysis"*. **16h00**: *"Estapar, Mixed Analysis - isso aqui na real seria uma junção de dois projetos, o Estapar padrnao e o GT Mixed Analysis.. o mesmo aqui Sicredi, GT Mixed Analysis.. aqui tbm Smiles, Whatsapp Interaction"*.

**16h02**: *"Isomorfismo do claude ai sai de onde está e entra em GT Mixed Analysis ... faça a correção retroativa ok"*. **16h02**: *"Mixed Analysis é o mesmo que GT Mixed Analysis. da o merge, (e sempre atualize retroativo, verifique se fez isso desde o ocomeço)"*. **Regra de atualização retroativa explicitada**: toda renomeação ou merge precisa refletir em tudo o que já foi classificado antes.

**16h08**: *"Coisa linda! :) Agora, vamos abrir as outras sessões de web, no caso, só pra apontar que outras ias não tem exportação de projetos ainda, o QWen tem, mas nao uso.. ai a gent einicia as CLI"*. Claude.ai e ChatGPT fechados; as outras web não têm projeto nativo; começou o bloco CLI.

Pra Gemini/Codex/CLI, o agrupador virou o **path do diretório**. **16h14**: *"/Users/mosx/.claude-worktrees/whatsapp-ds-analytics/nostalgic-tharp > Whatsapp Analysis ; /Users/mosx/Desktop/AI Interaction Analysis > AI Interaction Analysis ; /Users/mosx/Desktop/obsidian-plugins-workbench/.obsidian/plugins/obsidian-qualia-coding > Obsidian Qualia Coding"*. Cada path virou um project_group.

**16h44**: *"/Users/mosx - agora esse. da um aolhad ageral nas sessões pra nao achar que viu um e é sobre ele, pq essas pastas são mais raiz do sistema"*. Paths genéricos (tipo `/Users/mosx/`) exigiam olhar no conteúdo do chat pra decidir — não dava pra inferir pelo path.

**17h15**: *"Justa os dois datalab.. retroativo tbm"*. **17h17**: *"certo, agora temos GAS, Datalab + Gas e Datalab, junta tudo num novo chamado Datalab GAS (atualiação retroativa!)"*. Consolidação.

**17h21**: *"Perfeito. acho que agora matamos essa rodada 1 de atribuição de projetos baseado nos existentes. ficou show."*

Commit **17h50**: `feat: enrichment de project_group rodada 1 — 34 groups cross-plataforma, 5 fontes, notebook + doc de processo`.

A rodada 1 fechou com **34 groups** agrupando projetos nativos (Claude.ai + ChatGPT) + paths (Gemini/Codex/CLI). Registro manual, ditado de memória, com merges e atualizações retroativas. **17h26**: *"boa, tenta incluir essas coisas no doc que escreveu. agora a ideia é esmiuçar melhor os chats de cada projeto vendo se nao ficou agregado demais, sabe? e só no final vamos fazer aquele usando probabilidade etc que ja existia."*

A próxima pergunta estava colocada: *dentro* dos 34 groups, era preciso olhar chat por chat.

## 2. Rodada 2 — dissecação topic/secondary dentro dos groups (2/abr → 5/abr)

### O modelo nasceu redondo aos poucos

**2/abr tarde** (sessão `a2772575`), a rodada 2 começou. O que a rodada 1 agregava como *"Estatistica e Teoria"* ou *"Portfolio"* precisava ser esmiuçado: chat por chat. Cada conversa ganharia um **topic** (tema específico dentro do group) e, se aplicável, um **secondary** (outro topic que também cabia — a versão micro do multi-membership).

**12h00**: *"nessa frase: Progresso: 2 de 35 groups dissecados, 9 topics explicitos atribuidos, os groups são o que exatamente?"*. **12h02**: *"nao acha que a tabela de decomposição da o macro primeiro e depois a outra da o micro?"*. **12h12**: *"otimo! agora, acho que poderiamos fazer o seguinte, essas duas sessions Decomposicao e Registro de topics se tornarem abas, e exiberem o texto descritivo e a sua tabela, ainda expandida assim na largura"*.

Layout do notebook ficou com dois painéis em abas: **Decomposição** (chat → topic + secondary) e **Registro** (topic agregado, quantos chats tem). Isso virou o instrumento de trabalho por dias.

### Topic_type: classificar o classificador

**13h06**: *"o topic_type atividade quero mudar para research-analysis discussions"*. **13h07**: *"e o topic_type tema quero renomear para learning, ou studing, sabe?"*.

Apareceu a camada meta: topics não eram todos do mesmo *tipo*. Alguns são atividades (research-analysis-discussions, data-analysis, ux-research, management), outros são aprendizados ou leituras (learning, studying), outros são projetos em si (project, dev), outros são ferramentas ou categorias específicas (tech-dev, exploring-ideas). **`topic_type`** virou a dimensão acima de `topic`.

### "Grunt work"

**12h35**: *"Essas duas da correção e formatação markdonw poderia ser uma categoria tipo de trabalhos pontuais chatos, sabe? correções chatas de serem feitas, que nome seria interessante hein"*. **12h38**: *"gostei de grunt work.. acho que ele captura bem, é mais que mecanico ou pontual"*.

Categoria pra conversas que são micro-tarefas repetitivas — sem "projeto" óbvio atrás. Esse tipo de conversa, que IA costuma agrupar como "miscelâneo", ganhou nome próprio.

### Herança que não herda

**13h28**: *"mas então esse design que vc nao entendeu, o fato de herdar é só teorico, pq a dissecação vai atribuir mesmo assim deveria exibir lá.. nao entendo a confusão disso ate agora"*. **13h30**: *"pois é, é uma tabela a parte não é, então tem que popular ela"*.

A rodada 1 tinha dado um project_group pra cada chat. A rodada 2 **não herdava** isso automaticamente — cada chat precisava ser *explicitamente* re-registrado com topic. Foi confuso por horas pro CC entender: o project_group continuava, mas o topic era decisão nova. A dissecação não era derivada; era independente.

### GT Mixed Analysis — 117 convs em 4 topics + genealogia

**3/abr manhã** (sessão `8f7c0dcd`), o grupo mais complicado. **08h37**: *"perai, algumas coisas estranhas aqui.. sem projeto │ Claude.ai │ 76 │ 1.122 │ 27/mai/2025–27/fev/2026 ? nao tem projeto? que esquisito"*. Muitos chats do berço do projeto não tinham sido linkados a projeto nativo.

**08h41**: *"Eita.md ta como projeto real do gpt de qual ? e virou o que, sicredi? ta no pre-GT Mixed analysis? pq é o fio mesmo.. só essa parte ai de ponte que é o ouro pra mim"*. **08h58**: *"isso, exatamente, o ponto é, eita foi o primeiro, então o projeto / chat que teve isso é pre-GT Mixed analysis entende, ele foi de fato o germe kkkk.. ai o Main, acho que foi evolução disso"*.

Nasceu a genealogia **EITA → MAIN → Foundations**, o fio que ligava Sicredi ao que virou GT Mixed Analysis. Documentado em texto dentro do notebook. **09h03**: *"eu acho que a fase 1 e 2 ta ok! a 1 é pre e a 2 é o projeto vivo. ja na fase 3 vale quebrar um pouco"*. Sub-fases dentro do group.

Commit 3/abr **09h12**: `feat: dissecacao GT Mixed Analysis — 117 convs em 4 topics, genealogia EITA→MAIN→Foundations, timeline documentada`.

### Cross-reference entre groups

**09h45**: *"Vou com A, mas os secondary do tqsa e observatorio poderia referenciar um ao outro"*. **09h45**: *"Observatorio │ 7 │ Observatorio VoC │ project │ TQSA, e vice versa"*.

Secondaries podiam apontar pra outro project_group inteiro, não só topic. TQSA e Observatório eram sucessões temporais — um branched do outro. A secondary guardava essa relação.

### Dasa — 8 topics quebrando uma evolução

**3/abr 10h13** (sessão `55ef5665`): *"acho que vale quebrar esses projetos todos noemando como Dasa_ nome do projeto/frente"*. **10h17**: *"Dasa_UX Metrics - acho que aqui é painel medico.. que é o redesign da home.. tem essa.. acho que poderia agrupar esses dois em um novo grupo Dasa_Painel Médico"*. Sub-projetos com prefixo comum (`Dasa_`) dentro do project_group.

### Portfolio — descoberta de renderYAML + MOSx

**4/abr 10h57** (sessão `a6460712`), dissecando Portfolio: *"é tudo o mesmo! e puta achado, esse sistema renderYAML com Templater+MetadataMenu é algo que nem lembrava e pode ser util hoje em dia se bem aproveitado hehe.. maravilha.."*.

A dissecação estava **resgatando projetos esquecidos**. 59 conversas sobre renderYAML (sistema PKM antigo que eu tinha parado de usar) ressurgiram agrupadas. Mirror Plugin (35) e Qualia Coding (26) também apareceram escondidos no Portfolio.

### A rachadura no meio

**4/abr 12h14**: *"puta trabalho de preguiçoso que vc fez.. aplicou tudo, sem dissecar o resto,, ta com pressa filho da puta. só vamos ter que olhar de novo pra ux research que virou um bolo de coisa, e os outros vc nem"*. O CC tinha bulk-categorizado um bloco sem olhar conteúdo. Ficou marcado como débito pra rodada 3.

**12h29**: *"Cara.. o trabalho é simples bixo.. vc é bom de categorização, olha os topicos discutidos lá em ux research, e quebra nos topicos, vc olha e parece nao conseguir sugerir algo decente"*. Fechamento do dia.

### Normalização do vocabulário (4/abr noite → 5/abr)

**4/abr 12h57** (sessão `44fefc13`): *"opa! o projeto avançou bem a fase de classificação inicial dos projetos, ao estilo bottom-up, mas houveram muitas inconsistencias na nomenclatura.. pequenas variações etc.. Queria dar essa olhada."*. **13h00**: *"queria ir do mais basico primeiro, que é tipo correções de escrita de topics que acabaram ficando 'duplicados' só pela difrença de escrita"*. **13h03**: *"queria manter o formato kebab, é isso?"*.

Vieram os merges. Commits de **4/abr 23h-5/abr 00h**:
- `refactor: merge duplicatas topics/secondaries — 9 normalizacoes (estapar→Estapar, job-search→Job Search, etc)`
- `fix: Hotjar Deep-dive→Hotjar em todos assignments, research-analysis-methods secondary→Research Methods`
- `feat: vocabulario unificado topics+secondaries — 146 topics, 0 orphans, 15 secondaries promovidos, 9 merges de duplicatas`
- `fix: merge 11 secondaries do dict literal (sessoes 1-4) + 13 novos topics no vocabulario — 0 orphans`
- `fix: merge 6 duplicatas de escrita (business-design-research→Business Design, research-plan→Research Planning, etc). 154 topics, 0 orphans`

**0 orphans** virou meta: nenhum secondary sem correspondência no vocabulário de primary. Vocabulário unificado: se apareceu como secondary num chat, existe como topic primary em algum outro chat. 154 topics cross-plataforma.

### Fechamento da rodada 2 (5/abr manhã)

Commit **5/abr 11h35**: `fix: Coocorrencia vs ACM reclassificado (MCA+Sicredi), MCA/PCA→MCA, Estapar MCA eliminado, projeto→project`.

Commit **5/abr 11h38**: `feat: export parquet — topics_vocabulary (152 topics) + conversation_topics (3535 registros, 2010 primary + 1525 secondary). enriched_projects intacto`.

Dois parquets novos em `data/curated/`:
- **`topics_vocabulary.parquet`** — 152 topics, cada um com `topic_type`. Dicionário controlado.
- **`conversation_topics.parquet`** — 3.535 rows (2.010 primary + 1.525 secondary). Cada chat pode ter 1 primary e várias secondary.
- **`enriched_projects.parquet`** — da rodada 1, intacto.

A rodada 2 cobriu **38 de 38 groups**. Milhares de decisões manuais ditadas ao longo de 3 dias e meio.

### O saldo da rodada 2

**5/abr 15h19**, commit: `docs: diagnostico taxonomia + modelo V3 (Area→Domain→Codes) com brainstorm visual e proximos passos`. O diagnóstico foi explícito: dois níveis (project_group + topic + topic_type) ainda não resolviam toda a heterogeneidade do dataset. Precisava de um modelo mais rico — Area → Domain → Codes. Proposta que ia virar nb 13/14 dois dias depois.

A rodada 2 terminou com vocabulário fechado e dois parquets versionados, mas o **modelo** ainda ia evoluir.

## 3. V3 → granularidade assimétrica → entity hierarchy (5/abr tarde → 8/abr)

### A conversa V3 (5/abr 14h02-19h36 BRT, sessão `0ff180d6`)

A tarde começou com a exportação dos parquets já feita (11h38). Mas logo apareceu a inquietação: dois níveis não bastavam.

**14h11**: *"observei um ponto que me deixou inquieto: Preparando CV pra vaga de UX Lead chatgpt Work CV & LinkedIn Job Search assunto portfolio-organization, writing"*. **14h13**: *"uma outra coisa que notei tbm, tipo data-analysis, dev, são coisas maioires, sempre vai ter algo mais detalhado dentro deles, tipo dev, a linagugem / tecnologia utilizada"*.

**14h23**: *"Pois eh, esse responsabilidades vc ainda fechado demais, veja o caso do book Sumaré, não seria isso uma atividade? Enquanto domain? E os códigos poderiam ser sobre o livro em si"*. **14h27**: *"Mas aí que tá, agora dev poderia ser uma atividade.. assim como design, por exemplo.. e atividades não necessariamente são recorrentes"*.

Uma hora e meia depois, o modelo apareceu. **14h36**: *"financial é assunto mas tbm uma area, ao meu ver. poderia ser um tipo de natureza? e job search é ainda uma atividade de fato, e ai pensando no atividade que discutimos, poderiamos modelar"*. **14h38**: *"eu disse que atividades, como job search, são parte de uma area work, ok? só que job search em si é uma atividade.. e a tabela separada, seria chamada de actions"*.

**14h46**: *"supondo assim: chat N, N mensagens, codes codemirror, editor-customization > dominio projeto obsidian qualia codign, que tem atividades de dev e design"*. **14h48**: *"na real, eu acho que até esses codigos dev, design etc, seriam derivados viu, dos codigos principais, quase que como uma segunda camada?"*.

**15h03**: *"sim, e agora parece que chegamos no modelo interessante, o que vc acha? atualiza la e vamos discutir"*. Commit **15h19**: `docs: diagnostico taxonomia + modelo V3 (Area→Domain→Codes) com brainstorm visual e proximos passos`.

**Modelo V3**:
- **Area**: eixo amplo (Work, Personal, Academics, Financial...)
- **Domain**: projeto ou grande agrupamento (Obsidian Qualia Coding, Sicredi, GT Mixed Analysis...)
- **Codes**: tags granulares temáticas, derivadas da conversa (codemirror, editor-customization, cooperativismo...)
- **4 naturezas** dos itens: area, domain (com subtipo project/dev), code, exploring-ideas/studies

Mas o V3 **nunca virou implementação**. **18h53**: *"o que eu quero ver é, pra um item, o que foi gerado sobre ele na etapa anterior, e as novas colunas com sugestao do que e de onde veio sabe? pode ser uma nova como estamos fazendo aqui uma exploração"*. O V3 ficou como discussão até o dia 7 — quando apareceu uma alternativa diferente.

### Nb 13 — granularidade assimétrica (7/abr 12h32 em diante, sessão `ed342f98`)

**12h32**: *"ola.. queria que vc verificasse, do processo todo.. as etapas 3, 4 e 5.. como funcionou.. etc."*. **12h35**: *"pega mais leve.. o que quero entender de forma simples, o que foi feito: projetos relacionados com o que etc.. sem o tecnico"*.

Depois de olhar os notebooks existentes, uma proposta diferente. **12h57**: *"quero voltar a discussão que tinha colocado anteriormente antes de vc conhecer tudo que viu agora.. tipo, o grafico Sankey 0: projetos da plataforma → project_groups (rodada 1) seria o que discutimos la atras como o tratamento 0 dos dados"*. A abordagem que emergia: **contar a história pelos Sankeys**, seta por seta, acumulando camadas.

**13h02**: *"Boa, entendi.. vamos criar um novo noteboook que pega o grafico Sankey 0: projetos da plataforma → project_groups (rodada 1) EXATAMENTE COMO ESTA, NOA MUDA NADA DE NADA NO CODIGO DESSES GRAFICOS AO PORTAR!!!"*. Preservar o gráfico da rodada 1 como ponto de partida.

**13h35**: *"Smiles, Estapar, Eduzz NPS, DataLab GAS = atômico+fases, Work and Jobs esse aqui seria mais um agrupamento para coisas relativas a trabalho, sabe? nao sei se se encaixa tão bem"*. **13h37**: *"Qualia Core (+transcript) deveria ser atômico+fases, TQSA seria sub de observatorio na outra fase.. estatistica e teoria viravam um balde"*.

Apareceu o vocabulário: **atômico**, **atômico + fases**, **balde**. Nem todo project_group se comportava igual. Alguns eram compactos (atômico). Outros tinham fases temporais claras (atômico+fases). Outros eram miscelânea (balde) — e esses precisavam ser abertos conversa a conversa ou abandonados como container genérico.

**13h48**: *"assim eu consigo ter clareza real para poder alterar e corrigir de fato.. as tabelas etc nao dao a dimensão da coisa, enfim.. antes de qq correção, eu queria que plotasse um com com as 3 colunas num novo ultimo grafico"*. A visualização voltou a ser o instrumento de decisão — os Sankeys mostravam o que as tabelas escondiam.

A partir das **14h01**, começaram as correções estruturais visualmente dirigidas:

- **14h01**: *"Observatorio e TQSA nao tem sub, ambos deveriam ter, com o mesmo nome inclusive, e esses dois subs seriam de uma nova entity"*
- **14h09**: *"os entity onboarding smiles e onboarding more deveriam ser sub de um novo entity chamado More_Smiles"*
- **14h20**: *"queria criar um entity novo, caos nao exista, chamado meiuca. Seus subs vao ser os atuais entity: Unimed Meiuca, Print meiuca, Sicredi..."*
- **14h34**: *"qualiacore (transcript), whatsapp interactino, IA interaction, qualia codign, mirror notes, são filhos de Open source projects"*

**Entity / sub / sub-sub** — 3 níveis hierárquicos além do project_group. Diferente do V3 (Area→Domain→Codes, simétrico): aqui cada chat podia pular níveis. Um chat podia ter só entity (atômico). Outro podia ter entity + sub + sub-sub. A hierarquia **não era simétrica** — daí "granularidade assimétrica".

**14h27**: *"boa, mas eu queria que fosse na mesma logica que o anterior, do mais granular pro mai macro que estavamos faznedo, ee essa visao que me interessa, consegue criar um outro com essa regra inversa (PG > sub-sub > sub > entity)"*. A convenção final: `project_group → entity → sub → sub_sub`, navegável nos dois sentidos.

Commits de 7/abr **16h52** e 8/abr **08h09**:
- `feat(enrichment): notebook 13 entidades assimetricas + nb 12 duas setas`
- `feat(enrichment): categorizacao final nb 13 com 8 overrides e granularidade assimetrica`

Os 8 overrides viriam a ser regras pra casos que o schema base não cobria: promoção de secondary a primary, multi-membership com prefixo, re-entity de chats sem projeto, etc. Documentados no nb 14.

### Nb 14 — cobertura com "sem projeto" (8/abr manhã)

**08h11**: *"Boa, agora, se a gente fosse fazer um teste, criar um noteboook novo com esse exato mesmo grafico. e ai começar a considerar alocar as conversas que não possuem grupos lá nas plataformas"*. O problema: 1.257 conversas não tinham `project_group` porque nunca foram linkadas a projeto nativo.

**08h14**: *"então nesse notebook queria manter apenas o ultimo grafico, o que trabalhamos um monte, o resto pode tirar"*. **08h20**: *"criar uma tabela mostrando partes de sei la 10 conversas por vez pra ter uma ideia"*. **08h26**: *"deixa ele como hiperlink pro chat, quando houver. E como eu informaria vc, pelo conversation_id?"*.

A partir das **08h41**, começou a re-categorização das órfãs por inspeção direta. **08h43**: *"Markdown Tables Fix - Ernesto Estoque e entity Markdown"*. **08h48**: *"quero criar uma entidade Grunt_Consulta. Nela, vamos transformar CLI e Markdown como sub, mantendo seus sub atuais como sub sub. Queria outra Entidade agora chamada Freela, e agrupar as entidades atuais Indri[ve] ..."*.

**08h58**: *"quero destrinchar o Tech-Dev.. Ele é o unico que ta sem sub nenhum.. tentar separar por linguagem? sei la.. da uma olhada geral"*. **09h04**: *"entendi o que vc fez, mas nao quero mais o Tech-Dev como sub, quero os sub sub dele no lugar"*. Liquidação de containers genéricos — Tech-Dev sumiu como sub e virou entity direto.

**09h06**: *"quero que todas as conversas que convergem para a entidade Grunt_Consulta fossem movidas para o PG Grunt Work"*. Reconfigurando relações já estabelecidas. **09h11**: *"Agora mais uma entidade, chamada Personal Projects. a Entidade Notion Projects e toda sua estrutura de subs vira um sub de Personal Projects. Whatsapp Interaction e IA Interaction a mesma coisa"*.

Commits 8/abr **09h30-09h42**:
- `feat(enrichment): nb 14 categorizacao com orfas + reestruturacao agregadora`
- `feat(enrichment): nb 14 sankeys 12.A (5 niveis) e 12.B (project no lugar de PG)`
- `docs(research): metodologia categorizacao granularidade assimetrica`

Três Sankeys no nb 14: **12** (original), **12.A** com 5 níveis incluindo project_group virtual pras órfãs, **12.B** substituindo PG pelo projeto nativo. A metodologia da granularidade assimétrica virou doc em `docs/research/`.

### Nb 15 — dissecação das órfãs (9/abr manhã → tarde, sessão `7d21aca3` + `7056dcb9`)

**9/abr 10h00** (`7d21aca3`): *"Acho que pode agrupar melhor isso nao? me parece muito misturado, preciso de mais granularidade"*. Começou a passada conversa-a-conversa das 1.257 órfãs, mensagem por mensagem, aplicando as regras da granularidade assimétrica.

**10h07**: *"b4585ef1 - Vai para Obsidian Mirror Notes ; 9a61f052 (21/mar, 40m) Anthropic estudo qualitativo 'Qualitative minus qualia' - Esse vai como sub sub de IA Interaction com o nome de Anthropic Qualita[tive]"*. Ritmo de quem conhece cada chat de memória — IDs truncados, datas entre parênteses, decisão imediata.

**10h34**: *"o skiil vc colocou onde? ja existia um youtube-notebooklm ou similar, certo? foi la?"*. Detecção de duplicatas por nomenclatura. **10h39**: *"da merge nesses 2 PGs por favor, mantem o nome do maior"*. Merges retroativos — a mesma regra da rodada 2.

**10h53**: *"Vamso olhar com calma eles, traz em detalhes o qualia coding, o Notion+IA me parece algo como grunt_Consulta.. tipo MCP? MCP_Notion?"*. Criação de sub_subs específicos: MCP_Notion, Blog Post Fundamentação, R/Q-Analysis, Designerly Way of Knowing.

**11h01**: *"vamos pra 2024, ou antes até se houver mensagens"* — retomada cronológica, mês a mês, ano a ano.

Ao longo do dia, commits progressivos:
- **13h30** `feat(enrichment): dissecacao orfas nb 15 92% (864/938) + reflexao metodologica`
- **14h59** `feat(enrichment): nb 15 fechado 100% + GT Lixo + 5 recuperacoes`
- **15h18** `feat(enrichment): nb 15 classifica 17 chats NotebookLM + fix Pre-GT`
- **16h24** `feat(enrichment): nb 15 categoriza 120 NotebookLM + fix bug topic_promote`
- **16h28** `feat(enrichment): nb 15 fecha 100% — 3268/3268 human_ai categorizadas`

**3.268 conversas human_ai categorizadas, 100%**. Apareceu também o **GT Lixo**: 182 conversas que não era possível aproveitar (sem conteúdo real, abortadas, DALL-E perdidas, erros de plataforma). **5 recuperadas** do lixo após revisão caso-a-caso.

Commit **16h49**: `docs(research): seção fechamento metodologia — processo, inversão pragmática, leitura IA`. Registro da metodologia aplicada: o trabalho foi uma **inversão pragmática** — em vez de definir o método primeiro e aplicar, o método foi emergindo da inspeção dos dados.

### O saldo do arco V3 → nb 15

10/abr de manhã veio o fix `dedup` do merge (registrado no bloco 7 do `01-padronizacao-storyline.md`) e outro movimento: migração de um único chat (`c915b705`, berço do Qualia) de PG pra outro, retroativo.

Commit 10/abr **12h37**:
- `feat(enrichment): sankeys 12.C/D/E (forward, 5-col source, sem PG) + persiste entity_hierarchy.parquet + atualiza CLAUDE.md`
- `feat(qualitizing): 3 notebooks novos — timeline entities (dot plot), grafo hierárquico (networkx), timeline narrativa 2025+ (streamgraph por sub com annotations)`
- `docs(research): seção retrospectiva na metodologia — camadas de natureza distinta, PG como scaffolding, secondary→sub_sub, Sankey como método`

Quatro parquets em `data/curated/` depois de tudo isso:
- **`enriched_projects.parquet`** — rodada 1 (2.011 convs, 39 groups)
- **`topics_vocabulary.parquet`** — 152 topics com topic_type
- **`conversation_topics.parquet`** — 3.535 rows (primary + secondary)
- **`entity_hierarchy.parquet`** — 3.292 rows, hierarquia 4 níveis (PG → entity → sub → sub_sub)

A retrospectiva da metodologia (10/abr, `docs/research/metodologia-categorizacao-granularidade-assimetrica.md`) identifica explicitamente **camadas de natureza distinta**: project_group é scaffolding visual (útil pra Sankeys), entity/sub/sub_sub são a classificação real. E **Sankey como método**: a visualização não era saída — era instrumento de decisão.

**10/abr foi o último dia de categorização nova**. Os 3 dias seguintes foram os fixes do pipeline (13/abr TZ + órfãs), e o 14/abr começou o trabalho dessa série canônica.

## Fim do 02 — o que essas duas semanas de categorização mostraram

Nove dias entre a primeira rodada de project_group (1/abr 14h32) e o último commit de categorização nova (10/abr 12h37). Quatro parquets curados em `data/curated/`, 3.268 conversas human_ai 100% categorizadas, metodologia registrada em `docs/research/metodologia-categorizacao-granularidade-assimetrica.md`.

Três modelos sucessivos. **Rodada 1**: project_group, um nível, agrupamento por nome/path. Resolveu o "onde cada chat pertence, genericamente". **Rodada 2**: topic + secondary + topic_type. Resolveu o "o que foi discutido dentro de cada grupo", mas misturou dimensões no topic_type. **Nb 13-15**: entity → sub → sub_sub assimétrico. Resolveu a heterogeneidade via hierarquia que permite pulos de nível.

Nenhum dos três foi pensado no começo. Cada um apareceu como resposta ao que o anterior não resolvia. Os 4 parquets em `data/curated/` não são versões do mesmo trabalho — são **camadas complementares**. Rodada 1 sobrevive como scaffolding visual (útil pra Sankeys). Rodada 2 sobrevive como vocabulário controlado de topics. Nb 13-15 sobrevive como a classificação de fato.

O método veio dos dados, não sobre eles. *"Inversão pragmática"* foi o nome escolhido em 9/abr pra isso. Em autoetnografia aplicada a interações humano-AI, isso tem peso específico: o pesquisador e o material da pesquisa são a mesma pessoa em momentos diferentes. A categorização de 9 dias é também um exercício de releitura autobiográfica — o que era "bagunça" virou "fases", o que era "grupo genérico" virou "balde", o que era "projeto esquecido" virou 59 conversas de renderYAML preservadas com nome próprio.

Nada está conceitualmente redondo. O próprio registro da metodologia admite: *"secondary→sub_sub"* é transição em curso, *"PG como scaffolding"* é reconhecimento de artefato visual. A categorização é a camada mais instável do pipeline — e provavelmente a mais rica também, porque é a que carrega interpretação.

O que vem a seguir: a análise em cima disso. Mas isso é outro notebook.
