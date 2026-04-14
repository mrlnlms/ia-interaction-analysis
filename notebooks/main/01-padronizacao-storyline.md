# 01-padronizacao — storyline (rascunho)

> Narrativa da padronização do pipeline, em 1ª pessoa, baseada nos chats (`~/.claude/projects/`), commits git e docs. Escrita bloco a bloco, validada frase a frase.
>
> Período coberto: 28/mar/2026 (schema base) → 13/abr/2026 (fixes TZ + CC órfãs).

## 1. Schema base e primeiros parsers (28/mar manhã)

O schema base e os 5 primeiros parsers web saíram da sessão `iridescent-enchanting-steele` na manhã de 28/mar — já narrado na Parte II do `00-genese-storyline.md`. Recap curto:

- **9h38–9h44**: plano de um notebook por fonte + consolidador. Decisão: contas múltiplas (Gemini, NotebookLM) viram produtos separados no dataset.
- **10h00–10h26**: schema discutido — `conversations` + `messages` + `tool_results`, distinção user/system/assistant, `thinking` como campo separado, `attachment_names`.
- **10h45** *"sim bora"*. Subagents rodaram em série: Qwen (10h54) → Perplexity (10h56) → ChatGPT (10h56) → Claude.ai + NBLM inventory (10h59) → Gemini (11h04). 22 minutos sem interagir.
- **11h07**: primeiro EDA com tudo junto.

A partir daí, cada gráfico mostrou algo faltando no schema. Os dias seguintes foram corrigir isso.

## 2. Refinamentos de campos (28/mar tarde → 30/mar tarde)

Ainda na iridescent, **11h47**, já antecipei: *"expomos todas variaveis que tinhamos do export, montamos o schema, mas conforme a eda avança essas ideias vão surgindo.. entende? entao nao sei.. sreia uma v2 do squema?"*. O EDA estava rodando, e o schema ia ter que crescer.

**14h53**: *"Na real eu acho que isso sim deveria fazer parte do schema sabe? tipo quando entrar o claude code ele vai ser meio que por projeto sabe... o que acha?"*. Três minutos depois, commit `feat: campo project no schema + parser ChatGPT extrai 47 projetos (1042 conversas)`. Esse foi o primeiro campo novo pós-schema inicial — pensando no Claude Code que ainda nem tinha parser.

Dois dias depois, **30/mar manhã**, antes de começar a POC do NotebookLM, fechei pendências da véspera. Commit de **10h06**: `feat: campo url em todas as conversas, mode dalle, parser DALL-E no ChatGPT`. Três coisas de uma vez:

- **`url`** em toda conversa — pra abrir o chat original em um clique. Exemplos que eu tinha fornecido: `https://chat.deepseek.com/a/chat/s/a7087bd3-...`, `https://chat.qwen.ai/c/8eda3403-...`, `https://gemini.google.com/app/...`. Cada plataforma com seu padrão.
- **mode `dalle`** — valor novo pro campo `mode`, marcando conversas que geraram imagens via DALL-E.
- **parser DALL-E** dentro do ChatGPT — 17 imagens extraídas do export oficial, linkadas a 9 conversas.

**14h30**, commit: `feat: NotebookLM chat no schema (17 convs, 106 msgs) + word_count em 45k msgs (11.5M palavras) + pipeline com delta Claude.ai`. NBLM tinha chats também (não só notebooks), entrou no schema. `word_count` ganhou campo derivado em `messages`.

**16h01 a 17h00** (sessão `eventual-forging-sunrise`): sequência rápida de decisões de schema. **16h04**: *"Linkar gerações DALL-E a conversas ChatGPT - esse ta facil?"*. **16h07**: *"Enriquecer metadados NotebookLM e esse?"*. **16h12**: *"acho que sim, mas ja vale pegar tbm a estrutura de projects, nao?"* — 82 projetos Claude.ai entraram.

**16h51**: *"boa, acho que vale remover do schema o languagem.. isso nunca vai ser preenchido, o que vc acha?"*. Campo `language` saiu do schema — nunca tinha enchido de verdade.

**16h56**, commit: `feat: unificar ConversationProject cross-plataforma — 1.509 links (ChatGPT 1.042 + Claude.ai 385), 118 projetos`. A linkagem chat ↔ projeto, tal como as plataformas trazem, ganhou tabela própria: `conversation_projects.parquet`.

Em menos de uma hora, o schema fechou a parte de "campo vindo do export". Depois disso veio o code review.

## 3. Code review, refactor ToolEvent e schema dos CLIs (30/mar 17h-19h30)

**16h56**, já no finzinho da eventual: *"Perfeito.. acha que vale fazer um code review geral do que tem até aqui pra nao ficar nenhum rabo pra tras?"*. **17h00**: *"corrige tudo e alimenta la a sesscao de excessoes tbm com tudo."*. O CC rodou subagents, e saíram três commits em 11 minutos:

- **17h05** `fix: code review — merge conversation_projects, delta stale message_count, pending_tool leak, orphan messages, secao de excecoes`
- **17h09** `fix: Gemini conv_id collision, DeepSeek fragment concat, word_count nos processed, secao de excecoes atualizada`
- **17h11** `fix: DuckDB path escaping, Perplexity slug vazio`

Colisões de `conversation_id`, fragmento duplicado no DeepSeek, `word_count` que não tinha chegado nos parquets por fonte, path do DuckDB com aspas quebrando, slug vazio no Perplexity. O schema tinha crescido rápido; tinha que alinhar o que os parsers produziam.

**17h06**: *"e esses itens? 6 │ Gemini: conv_id pode colidir entre contas │ Risco baixo, 2 contas com IDs opacos │"*. Alguns itens ficaram como exceção documentada — nem todo risco virava fix imediato.

Nova sessão às **17h12** (`mutable-sleeping-ember`): *"Faça um codereview geral do projeto (tudo que for relativo a claude-code, podem ter erros mas nao precisam entrar aqui, pq sera o proximo passo de fato no projeto apos passar pelo code review)"*. Segunda rodada, agora focada no Claude Code antes dos parsers CLI entrarem. Commit **17h23**: `fix: code review — _ts None-safe, merge dedup, DuckDB context manager, pipeline hardening, logging, 10 novos testes (92 total)`. Hardening do pipeline inteiro.

**17h40**: *"Boa! agora, vamos olhar para outra coisa, vamos tentar fazer os parsers e trazer pro projeto o conteúdo do codex e do gemini"* — detalhes dessa decisão e da implementação dos 3 parsers CLI estão no `00-genese-storyline.md` (Parte II, seção "30/mar noite"). Do ponto de vista do schema, dois commits marcam a mudança:

- **18h21**: `refactor: renomear ClaudeCodeEvent → ToolEvent, adicionar conversation_id e mode cli`. A classe era Claude-Code-específica; virou `ToolEvent` genérico pra suportar Codex e Gemini CLI também. Ganhou `conversation_id` pra linkagem direta e `mode` com valor novo `cli`.
- **18h23**: `feat: 3 parsers CLI — Gemini CLI, Codex e Claude Code (110 testes)`. Três parsers derivando de `BaseParser`, seguindo a mesma interface dos web.

Às **18h56**, commit: `feat: interaction_type (human_ai/ai_ai) + parent_session_id no schema Conversation`. A discussão ficou no 00-genese; a flag saiu direto do argumento *"pra isso precisa ter um flag no parent"* (18h43). Dois campos novos em `conversations`:

- **`interaction_type`** — `human_ai` pra conversa iniciada por mim, `ai_ai` pra subagent.
- **`parent_session_id`** — aponta pra sessão pai quando `interaction_type = ai_ai`. Null nos demais.

**18h58**: `feat: Fase 2B — subagents Claude Code (interaction_type ai_ai, parent_session_id, copia incremental)`. **19h21**: `fix: subagent conversation_id usa filename (evita colisao com parent sessionId)` — o `sessionId` no JSONL do subagent colidia com o do parent, passou a usar o nome do arquivo como chave. **19h29**: `fix: code review — event_id collision, null timestamp sort, message_id unico nos tool events`.

Final da noite: schema da Fase 2 fechou com 10 parsers, 4.940 conversas, 160k mensagens, 80k tool events.

## 4. Arquitetura de dados: backlog, curated protegido, merge acumulativo (30/mar 22h-23h33)

Depois do schema da Fase 2 fechar e o pipeline passar por code review, restava uma inquietação. **22h43**: *"boa, eu quero que crie um documento de backlog formalizado no projeto.. parece que as coisas estao um pouco desorganizadas nesse sentido.. o que acha?"*. Em 48h tinha saído muito — 10 parsers, 4.940 conversas, 160k msgs, schema + refactor + CLI + subagents. Faltava um lugar único que dissesse o que estava feito e o que faltava. Commit **22h44**: `docs: backlog formalizado — concluido, pendente, lacunas, base atual`.

**22h45**: *"boa, alem disso acho que precisa sistematizar isso nao acha? em algum arquivo, sei la"*. Commit **22h54**: `docs: regras de gestao de docs no CLAUDE.md — o que atualizar e quando, sem duplicacao`. Backlog no `docs/backlog.md`, contexto na memory, CLAUDE.md marcando quem atualiza o quê.

**22h46**: *"e tudo que foi feito foi posto lá? em que nivel? achei que tinha um roadmap no projeto mas pelo jeito nao né... tinha uma ideia de versionamento de dados.. mas nem sei onde ficou isso"*. A ideia de versionamento de dados voltou ao debate dali a pouco.

**23h02**: *"boa, me ajuda com isso, agora lembrei da questão em aberto... entendo o ponto, mas vamos pensar de forma mais ampla, pega por exemplo o cenário de amanha eu adicionar as novas sessões do claude code...só pra stressar, ou mesmo um novo chat"*. A pergunta era direta: o que acontece amanhã quando eu rodar o pipeline de novo? Os parsers iam sobrescrever os parquets. O merge ia sobrescrever o unified. Se algum dado curado manualmente tivesse entrado em algum lugar, ia ser apagado.

**23h05**: *"pois é.. precisamos tomar ese cuidado, anota como alerta pro projeto, NAO PODE DELETAR, tipo, acho que essa era a pegada de versaionamento de dados que tava no memory? pra esse tipo de coisa?"*. Commit **23h06**: `docs: alerta dados curados, arquitetura enrichment (algoritmico vs curado), data/curated/ protegido`. Duas categorias de enrichment ficaram marcadas:

- **Algorítmico** (recalculável): `data/processed/` e `data/unified/`. Pode ser apagado e regenerado pelo pipeline.
- **Curado** (humano): `data/curated/`. Categorizações manuais, correções, decisões. Nunca sobrescrito pelo pipeline.

**23h08**: *"perfeito, mas vc entendeu o cenário, certo? temos os dados aqui.. ok.. os RAW do projeto eu entendo que já poderiam ser deletados, ou boa parte deles, certo? ai amanha jogo mais um raw novo (num cenario hipotetico que eu esvaziei a pasta)"*. Commit **23h11**: `feat: merge acumulativo — unified so cresce, nunca perde dados ao re-rodar pipeline`. Regra: se um raw sumir do disco, o dado correspondente continua no unified. Re-rodar o pipeline nunca perde dados.

**23h17**: *"acho que vale colocar algo no nosso backlog que é o seguinte, um processo de inserção de dados, assimc omo o markdonw que citei, pra add novos chats etc.. vou pensar em ideias de como coletar esses dados ao longo do tempo"*. Commit **23h17**: `docs: backlog — sistema de ingestao continua (web, CLI, manual, infra)`.

**23h23**: *"Legal, vamos entrar nessa fase. sabe o que queria, tipo uma pasta pra docuemntar a parte formalizada que temos ate agora.. pra fazer os enrichment, tipo, produtizmos até aqui no noteboook, ai virou parte do pipeline, sabe?"*. Commit **23h24**: `docs: pasta enrichment com README e spec do episode_id (logica, limitacoes, checklist)`. Pasta `notebooks/enrichment/` marcada pra tudo que é derivação em cima do unified.

Commit **23h33**: `docs: nota metodologica — vies da IA na categorizacao de uso, autoetnografia como corretivo`. Última nota do dia, registrando que a IA teria viés próprio ao categorizar padrões de uso e a autoetnografia seria o corretivo.

Do schema da manhã ao `data/curated/` protegido da noite, 30/mar fechou com 10 parsers, Fase 2 CLI + subagents, arquitetura algorítmico/curado, merge acumulativo e a pasta `enrichment/` aberta.

## 5. Fase 3 parsers manuais e os 18 notebooks data-profile (31/mar tarde-noite)

Tarde de 31/mar, parsers da Fase 3 saíram em 7 minutos:
- **14h24** `feat: parser clippings_obsidian — 21 conversas MD com frontmatter YAML`
- **14h26** `feat: parser copypaste_web — 5 conversas plaintext com marcadores por plataforma`
- **14h29** `feat: parser terminal_claude_code — 3 sessoes pre-pipeline com tool events`
- **14h30** `feat: registra 3 parsers Fase 3 no pipeline (clippings, copypaste, terminal)`
- **14h31** `docs: atualiza backlog e CLAUDE.md — Fase 3 completa (13 parsers, 153 testes)`

Cada um lê do `data/raw/Manual Saves/`, segue a interface do `BaseParser`, devolve `Conversation` + `Message`. Detalhes dos 3 grupos no `00-genese-storyline.md` (Parte II, "Manual Saves").

**14h35**: *"boa!!!! agora sim! Queria agora olhar para outra coisa.. temos os notebooks individuais, né? o que eles pretendem mostrar? eles são padronizados? como ta isso?"*. Os notebooks por fonte (`01-inventario-deepseek.qmd` etc.) tinham sido feitos quando ainda não existia pipeline — liam os JSON crus diretamente, eram POCs.

**14h45**: *"podia ficar assim então: archive/poc-exploration-data/eda e archive/exploration-data-poc/feature-engeneering"*. Os antigos foram pra `notebooks/archive/poc-exploration-data/`.

A partir das **15h21**, discussão do que substituiria. Você trouxe a ideia dos tipos: *"uma coisa que nao é bem dados e tals, mas quem sabe pode vir a ser algum tipo de categorização, a pensar, é os tipos de plataforma.. tipo os chats, os cli e o notebook que é um caso particular"*.

**16h32**: *"pensa que seria uma pasta tipo introduction aos dados sabe? responder tipo a pergunta: o que os dados trazem nisso aqui do macro ao micro por ferramenta"*. **16h39-16h40**: tipos fechados. *"é isso, mas eu quiss trazer a ideia de projetos pelo fato da diferença, mas talvez um subtipo dentro de web fica bom, mas eu chamaria de rag e não notebook"* → *"acho que como web-rag linkando direto pros notebooks das contas"*. Três tipos: `web-chat`, `web-rag`, `cli`. NotebookLM virou `web-rag`.

**17h09**: *"ok, mas o nome introduction ta ruim, o que seria mais adequado pensando em projeto serio?"*. Pasta virou `data-profile`.

**17h15**: *"bora"*. Commits **17h42-17h47**:
- `feat: modulo notebook_config — constantes compartilhadas (COLORS, LABELS, TYPES)`
- `feat: notebook template data-profile — 07-deepseek com 15 secoes`
- `feat: 18 notebooks data-profile — profiling descritivo do macro ao micro`

18 notebooks: 1 consolidado geral + 1 por tipo (web-chat, web-rag, cli) + 14 por fonte/conta (incluindo subcontas Gemini e NotebookLM).

Mas no meio da implementação, **17h16**: *"sim, faz, mas não é tudo isso se fizer de forma efetiva, nao quiser ficar cirando o codigo toda vez.. faz um, depois duplica todos arquivos e a só atualiza a query, pq tão grande?"*. Você já tinha visto o problema — 18 arquivos com mesma estrutura ia ficar inviável.

**18h03**: *"entao, uma coisa que to pensando.. agora vou revisar, vou pedir isso e diversas outras coisas.. toda vez vai mudar 18 arquivos,, é uma falta de performance idiota, nao tem como tornar isso mais customizado? tipo, muda um arquivo"*. **18h04**: *"sim, devia ter sugewrido isso,,, olha o desperdicio"*. Commit **18h09**: `refactor: notebooks data-profile com template+include — 1 template, 18 stubs`. Cada notebook virou stub que define `SOURCE` + `SOURCE_FILTER` e dá include no `_template.qmd`. Mudar uma seção: edita 1 arquivo, propaga pros 18.

Commit **18h22**: `fix: callouts condicionais no template — so aparecem quando nao ha dados`. Último ajuste do template do dia.

Daí em diante, o template virou a referência. Suas seções 2.1 → 2.5 (title, model, account, mode, project) consolidaram a ordem que você descreveu como "ordem certa" — title como entrada, project como fechamento. Mas como você notou: os campos já existiam todos antes, em momentos diferentes do mês. O template foi a primeira vez que apareceram juntos numa sequência única.

## 6. Reescrita do template e enrichments dos campos (1/abr 10h-13h51 BRT)

Manhã de 1/abr, com os 18 notebooks data-profile rodando, bateu o ímpeto de organizar melhor a leitura. **10h05** (sessão `5ec45e70`): *"Boa, agora quero organizar melhor esse noteboook. Faça uma analise critica sobre o storytelling da coisa, o literate programming, sabe? quais seriam suas sugestões (nao mexa, vamos discutir)."*. **10h08**: *"hoje nós usarmos esse template como a porta de entrada para os dados, acho que aqui o literate entra para conceituar tudo"*.

A primeira sessão refatorou layout (gráficos em blocos separados, tabelas mais largas), mas o template foi reescrito do zero numa sessão nova.

**10h54** (sessão `32c59927`): *"Olá! quero que vc me ajude a construir, aos poucos, notebooks do zero. A ideia é seguir a estrutura de templates hoje usado no data-profile. Acho que a ideia seria zerar o template e irmos adicionando BLOCO A BLOCO, JUNTOS, sem sair escreve[ndo]"*. Modo de trabalho explícito: literate programming, bloco a bloco, junto.

A reescrita seguiu a Seção 1 (Conversas) e foi pra Seção 2 (Diagnóstico de cobertura). **11h26**: *"acho que a proxima coisa a ser feita é tratar a questão dos projetos que não tem title. Isso aconteceu por algum motivo que desconheço. Como explorar isso aqui no notebook?"*. **11h28**: *"sim, cria um heading / sessão para isso. e vai aos poucos"*. Nasceu a Seção 2.1 (title).

**11h41**: *"teria como colocar uma condicional para exibir esse caso, mas sem mexer muito, tipo se title for 100% coberto, nao mostraria o bloco / sessão 2.1 Conversas sem titulo"*. Callout condicional — só aparece quando tem dado pra mostrar.

**11h47** veio a fala que selou o resto:

> *"agora no bloco 2.1, quero um link para um novo notebook, que seria um enriquecimento gerando titulos via llm. A gente linka pra essa pagina e pensa em como tratar... a ideia é: identificamos o gap na visualização dos dados, encontramos [a saída]"*

Identificar o gap na visualização → linkar pra enrichment. Esse é o gesto exato em que padronização termina e enrichment começa: o template *expõe* a lacuna, o link *aponta* pra onde a IA vai preencher.

A sequência depois disso virou padrão:

- **Title** (11h47-12h30): enrichment com LLM (Claude API), gerando títulos sintéticos.
- **Model** (12h41-13h18): inferir `model` nas conversas via mensagens, com fallback por data de lançamento. *"Resultado: cobertura de modelo em conversations passa de 29.4% para 99.9%."*
- **Account** (13h23): default `hello` onde estava vazio. *"esses podem ser preenchidos pelo mesmo account hello usado no gemini"*.
- **Mode** (13h26): exploração se valia notebook próprio.

**13h38**: *"Quero que crie um artigo detalhado do que foi feito aqui, nao replicar codigo nem nada disso, mas um histórico salvo em markdown dessa primeira parte de exploração de dados + enrichment"*.

**13h42**: *"Agora vamos tratar o ultimo caso, projects. Aqui vai ser legal de trabalhar! :) Coloca isso como proximo passo no memory, e atualiza os docs com isso"*.

Projects como **último caso**. A ordem 2.1 → 2.5 (title, model, account, mode, project) ficou marcada aqui — title como entrada (problema mais visível), project como fechamento (problema mais complexo). Não é a ordem cronológica de quando os campos nasceram (project é de 28/mar, title sempre existiu); é a ordem **conceitual** de cobertura, do mais simples ao mais profundo.

**13h51**: *"ta ok.. commita e no final me da o prompt pra eu começar outra sessão aqui ja entendendo tudo que vai ser feito"*.

Commits da sessão (1/abr):
- **13h25** `feat: template data-profile reescrito bloco a bloco + enrichment de title, model e account`
- **13h39** `docs: registro de processo data profiling + enrichment, mode enrichment, ajustes template`
- **13h44** `docs: secao 2.5 project no template, proximo passo documentado, estado atual atualizado`
- **13h51** `fix: secao 2.5 project mostra cobertura por fonte em vez de top projetos`

A partir das **13h53** começou nova sessão (`aabdc70e`) já com projects, e a coisa virou rapidamente o trabalho de **project_group** — agrupamento cross-plataforma de projetos manualmente curados. Isso já é categorização. Vai pro `02-categorizacao-storyline.md`.

A padronização "pura" — transcrição 1:1 do export, com cobertura sistematicamente exposta no template — fechou aqui. Tudo daqui em diante é construído em cima.

## 7. Fixes estruturais (2/abr, 10/abr, 13/abr)

A padronização "pura" tinha fechado em 1/abr, mas três bugs estruturais apareceram nos dias seguintes — todos descobertos durante o trabalho de categorização ou de reconstituição narrativa. Cada um corrigiu uma camada do pipeline que tinha passado despercebida.

### 2/abr — parser CC perdendo 10.7k mensagens

Enquanto categorizava project_groups na sessão `376cbc60`, **18h03** (BRT): *"é isso que nao entendo, pq essas conversas do claude code escondem as minhas mensagens, o que ta rolando?"*. O parser do Claude Code estava descartando user messages cujo `content` viesse como string (em vez de lista) — acontecia em alguns casos do JSONL.

**18h11**: *"puts.. sera que seria possivel resolver isso agora sem impacto no resto? como ficaria o fluxo de trabalho?"*. **18h14**: *"vamos commitar e então investigar isso e o impacto de poder corrigir agora com o carro andando"*. **18h18**: *"vamos, ja tem commmit, qualquer coisa voltamos"*.

Commit **18h19**: `fix: parser claude_code — user messages com content string (nao lista) eram descartadas, 10.7k msgs recuperadas`. O parser passou a aceitar `content` como string ou lista. **10.7k mensagens** que estavam fora do dataset entraram.

### 10/abr — merge dedup, inflação 4x

Trabalhando no enrichment de órfãs (nb 15) na sessão `e7733216`, **08h14** (BRT): *"tenho uma duvida, varias vezes diz que vou perder certas categorizações que foram feitas manualmente.. isso ta correto afirmar?"*. **08h15**: *"Bora fazer isso então... quero ver o resultado final.. mas ainda com ressalvas, tenta sei la, faz um commit pra se algo der erraado né.."*.

O merge acumulativo (criado em 30/mar 23h11) estava replicando rows nas tabelas auxiliares — `conversation_projects`, `project_metadata`, `guides`, `sources`. Cada re-run do pipeline inflava 4x.

Commit **08h18**: `fix(merge): adiciona dedup pra conversation_projects, project_metadata, guides e sources — corrige inflacao 4x no merge acumulativo`. A regra do merge acumulativo (unified só cresce) tava certa, faltava deduplicar antes de gravar.

### 13/abr — TZ naïve e CC órfãs reconstruídas

Ontem à noite, durante a reconstituição da gênese pra escrever o storyline do 00, dois bugs grandes apareceram em sequência. Estava tentando localizar o post LinkedIn original (25/fev) no dataset e os timestamps não batiam.

Sessão `b687a49e`, **22h22** (BRT): *"mas que caralho! vc tem que usar do mesmo horario dos outros pra entender qual é o timestamp correto do gemini, que lerdeza meu deus!!!"*. O Gemini conta `acc-1` exportava timestamps em `+03:00` em vez de `-03:00` (BRT). Acumulado em todas as conversas dessa conta, jogava o gráfico inteiro pra frente.

**22h32**: *"aplica o patch sim, bora corrigir isso! depois, documenta isso em algum lugar, como passou sem ver etc, meio que um historico"*. **22h39**: *"commita primeiro e voltamos pro brainstomring."*.

Commit **22h39**: `fix(parsers): timestamps em BRT naive + patch gemini acc-1 (+03:00→-03:00)`. Todos os parsers passaram a normalizar via `BaseParser._ts` para BRT naive (`America/Sao_Paulo`, sem tzinfo). O patch específico do Gemini acc-1 cuidou da inversão de sinal.

Logo depois, ainda procurando uma sessão CC anterior que devia ter o post original, descobri que tinha sessões CC inteiras faltando. **22h54**: *"nao, na realidade o caminho para essas conversas existem e nao foram deletadas, quero que investigue. to achando que fez merda em apagar elas viu... sabe o caminho da pasta raiz do claude onde as conversas sao salvas né?"*. **23h06**: *"o que to achando é que tem resultados em subagentes.. eles se conectam com nada, ficaram orfas? é isso?"*. **23h13**: *"aplica, mas so pra entender, poe pra mim as datas desses 'orfaos' ai.."*.

Eram 352 sessões CC entre 13/jan e 28/fev/2026 cujo JSONL raiz tinha sumido upstream. Os subagents existiam (1.723), mas sem parent não entravam na unified. O fix reconstruiu stubs parent a partir de `~/.claude/usage-data/session-meta/`, preservando `first_prompt`, datas e contagem original.

Commit **23h18**: `fix(parsers/cc): resgata 352 sessões órfãs com stub parent via session-meta (+1.723 subagents antes descartadas)`.

Os stubs ficaram identificados por `title LIKE '[orphan parent — % msgs originais, JSONL perdido]'` — pra filtrar em análises de conteúdo, já que o `message_count` do stub não bate com mensagens reais no banco.

### A coda dos 3 fixes

Os três bugs apareceram exatamente quando o pipeline era *usado* — não em testes. O parser CC quando você foi categorizar project_groups. O merge inflado dentro do `nb 15`. O TZ e as órfãs ao resgatar a sessão de 25/fev pra escrever o 00. Cada fix veio de um uso forçando o pipeline a ser correto.

Daqui em diante, tudo é categorização — `02-categorizacao-storyline.md`.
