# 00-genese — storyline (rascunho validado)

> Rascunho de narrativa do começo do projeto. **Todos os blocos abaixo foram validados frase a frase pelo Marlon em sessão de 13-14/abr/2026** — não é draft IA-gerado como o `BRIEFING-genese-notebook.md` ou versões anteriores do `00-genese.qmd`.
>
> Estrutura provisória em duas partes. A separação final (notebooks distintos, seções, callouts técnicos) será definida depois. Por enquanto, fica marcada a transição entre conceitual/metodológico e técnico.

---

## Parte I — A gênese

Dia 24 de fevereiro de 2026 foi um dia normal de trabalho: tocando análise de NPS pra cliente, comparando embeddings num pipeline de WhatsApp, mexendo na CLI nova do Obsidian pra gerar um overview do meu vault. No meio disso, esbarrei num comando do Claude Code que eu não conhecia: `/insights`. Rodei por curiosidade. E o que voltou foi análise de texto sobre *mim* — meu ritmo, minhas fricções, um perfil: *"prolific, iterative builder"*. Levei um choque. No dia seguinte, cheguei a postar sobre isso no LinkedIn. Mas isso desdobrou em outras coisas.

Onze dias depois do post, em **8 de março** por volta das 19h25, abri cada uma das AIs que eu usava — chatgpt, qwen, deepseek, gemini (nas duas contas), perplexity, codex — e colei o mesmo prompt em todas, uma atrás da outra, em meia hora:

> *"Estou fazendo um BACKUP COMPLETO do meu perfil nesta conversa para fins de arquivamento e RESTORE futuro. Quero que você extraia e me entregue o MAIOR VOLUME POSSÍVEL de informações..."*

Um arquivo de perfil por AI. O resultado ficou meio bagunçado — não era feito pra virar isso aqui. Na época não tinha relação nenhuma com este projeto.

Um mês depois do post, dia **26 de março de 2026**. Manhã inteira num projeto antigo de mixed methods. **13h23**, mandei no claude_ai:

> *"sabe se é possível acessar os chats do chatGPT de alguma forma automatizada? [...] Tipo um backup local mesmo."*

**13h42**, mesma coisa no gemini: *"Como faço para baixar os chats das sessões aqui do Gemini?"*. **14h01**, no Claude Code: *"Where are Claude Code conversation history files stored on disk?"*. **14h26**, `/init` numa pasta nova no Desktop chamada `AI Interaction Analysis`. Em pouco mais de uma hora, a dúvida virou projeto.

Na madrugada do dia seguinte, **3h16**, abri uma conversa no claude_ai e classifiquei o que estava fazendo:

> *"É um projeto híbrido entre quatro coisas: 1. Personal informatics / quantified self. 2. Autoetnografia digital. 3. Estudo longitudinal N=1. 4. Research data pipeline. Então eu classificaria como: um estudo autoetnográfico longitudinal, orientado por dados, sobre interação humano-IA."*

Dez minutos depois: *"nao tenho teoria nenhuma.. kk me ajuda niso"*. Contei o fio — tinha saído do Notion pro Obsidian, rodado arqueologia nos projetos antigos — e às **3h58** já explicava a prática: *"muitas vezes a mesma pergunta/prompt pra todos eles pra ver as diferentes respostas"*.

---

## Parte II — A viabilidade da coleta

*Antes de qualquer análise, teve um sub-projeto: provar que dava pra baixar os dados. Cada plataforma tinha um formato, um limite, uma barreira. Começou na mesma noite do `/init`.*

### DeepSeek, Qwen e Claude.ai — os exports que vieram prontos

Antes do Perplexity quebrar o ritmo às 19h18, a noite de 26/mar tinha sido leve. Três exports oficiais entraram no `data/raw/` sem precisar de ferramenta nenhuma.

**15h43, DeepSeek**: *"pronto, a primeira pasta com o backup, do deepseek. É a mais leve por enquanto. Quero fazer contigo um trabalho diferente, vai me instruindo ao inves de criar e codificar as coisas ta.."*. `conversations.json` de 3.2MB + `user.json`. 78 conversas. **15h58**: *"com isso conseguimos criar um documento com uma tabela com a lista de todas conversas, com datas de inicio e fim?"* — começou o primeiro inventário.

**16h25, Qwen**: *"boa, agora vamos olhar pro qwen. Pode fazer tudo."*. Um arquivo só, `Qwen Chat Export.json`. Cinco minutos depois, **16h30**: *"Total: 110 conversas / Periodo: 2025-02-04 a 2026-03-26 / Com attachments: 49"*.

**16h31, Claude.ai**: *"agora o do claude! o gpt nao vem de jeito nenhum esperar ate amanhã pra ver."*. A pasta `Claude Data Mar 26 2026` caiu no raw — export oficial via Settings → Data Export. Só que o Claude.ai tem um detalhe estrutural que só ia aparecer dias depois: o export **não traz a ligação entre projeto e chat**. Isso vira fricção real em 30/mar, quando começar o trabalho de linkagem.

Três plataformas, uma hora de trabalho. Depois foi a vez do Perplexity.

### Perplexity — o primeiro scraper (26/mar noite)

Mesma noite do `/init`, ainda acertando o raw das outras fontes, bati na primeira plataforma sem export nativo. **19h18**: *"Maravihla, agora o Perplexity não possibilita download em batch, tenho que fazer um a um.. e baixa em formato markdonw, que perde as datas, ai precisaria ficar renomeando na mão, pesquisei rapidamente aqui e achei isso, que acho que poderiamos usar parte do acesso que ele usa para fazer o batch?"*. Mandei um link de um repo no github.

**19h22**: *"cara, contando no olho deve ter umas 50-70.. mas é chute."*. **19h23**: *"não valeria a pena usar em node.js mesmo? ou tanto faz?"*.

Acabei rodando uma tool chamada `perplexity-history-export` (v1.1.0, TypeScript + Playwright com persistent profile) na pasta `~/Desktop/perplexity-ai-export` — ficou como subprojeto fora do repo principal.

Os primeiros erros saíram rápido. **19h36**: *"Failed to load extension / Manifest file is missing or unreadable"* — tinha tentado carregar como extensão Chrome antes. **19h39**: `Invalid option: expected one of "dynamic"|"static"` no `.env`. **19h40**: *"ele fica abrindo e fechando.. não da tempo de eu fazer o login.."*. **19h45**: *"MESMA PORRA DE TEMPO1!!"*. Login expirava antes de terminar.

**19h46**: *"Launching browser with persistent profile... / ✓ Already logged in! / ✓ All conversations already processed!"* — checkpoint antigo de uma das tentativas. Resetei tudo. **19h54**: *"tala o browser aberto.. agora pera, eu tenho que entrar um a um? é isso?"*. Não — o script fez: *"Fetched 20 threads (offset 0, total 20) / ... / Total threads discovered: 78 / Saved thread index to exports/threads-index.json"*.

**19h58**: *"Boa.. vc ta capturando as datas tbm né? vai precisar e lá tem isso é super importante. O script ta rodando ta no 40/78 ja"*. **20h01** `npx tsx export-all.ts` terminou — 78 threads extraídas. Arquivos copiados pra `data/raw/Perplexity Data/`.

**20h09**: *"Docuemnta isso por favor em algum lugar... e o projeto vai ter que ficar aberto aqui né.. tipo, a ideia foi usar o bendito do nodejs pra nao refazer o parser mas foi isso que fizemos certo?"*. O scraper ficou como subprojeto separado.

### Gemini — duas contas, dois formatos, um match

**9h16** da manhã de 27/mar, abri o Claude Code na pasta nova — *"Conhece o projeto já? Que pé estamos?"*. **9h24**: *"o gpt nao manda o link com os chats.. [...] Vou tentar baixar do gemini que ainda não tentei, mas sei que da."*. **9h25**: *"Pesquisa pra mim na internet como faço pra fazer isso."*. O CC listou Takeout + algumas extensões de browser. Escolhi uma — repo fora do ar. As outras eram todas *"um chat por vez"*, sem bulk. **9h46** voltei pro caminho oficial: *"Quais os passos para conseguir usar o takeout?"*.

Segui o fluxo do Google Takeout, **9h50** colei dois prints: *"olha como parece que ele exporta.. html? normal?"*. O Takeout entregava um `MyActivity.html` — não JSON, não markdown, um HTML de página de atividades.

Dois problemas apareceram rápido. **10h29**: *"entao, mas nao tem o link pro chat.. nao adianta saca?.. e eu consegui baixar as activities, mas olha o formato que essa bosta salva: '/Users/mosx/Downloads/Takeout/My Activity/Gemini Apps/MyActivity.html'"*. **10h31**: *"Cara. ele nao mostra o chat completo ai... já foi uma coisa que percebi, tem conversas bem mais longas, ele estrutura, mas faltou o conteudo completo.. :/"*. O Takeout trazia timestamps e títulos, mas truncava o conteúdo. E não trazia o link pra abrir o chat original.

**10h19**: *"Vamos começar a testar, v c abre e mapeia o html que precisa, a gente vai iterando, sei la.. o que acha? precisa de algum input?"*. Ia rolar scraping direto do gemini.google.com. **10h32** passei as URLs e o fragmento de HTML da barra lateral: *"https://gemini.google.com/app/358b441677cc91c7 , https://gemini.google.com/app/59915fb78fb6f8c7 ... o html: `<div _ngcontent-ng-c4163469229="" class="chat-history mobile ng-star-inserted">...`"*. **10h34** colei o HTML do container interno de uma conversa. Iterando.

Primeira rodada, conta 1 (`hello.marlonlemes@gmail.com`): login do navegador OK, export quebrou duas vezes. **11h08**: *"Qual foi o resultado? quais metadados vc pegou? e cara, a ideia seria pegar toda conversa.. Fiquei curioso como lidou com a pagina que tinha um layout diferente mostrando a pesquisa profunda dos repoositorios de pesquisa."*. **11h10**: *"é,, acho que tem o cap de 10, e os dados de data temos naquele outro arquivo que te passei né."* — cap de 10 conversas visíveis na barra lateral, datas viriam do MyActivity.html.

**11h25**: *"Não, primeiro, quero que registre o processo, pra gente rodar o 2 depois.. agora, neste caso do gemini maldito vamos precisar trabalhar os metadados lá."*. **11h30**: *"Bora fazer po.. copia o arquivo da activities pra junto com o scrap e vamos criar esse match logo"*. Duas fontes juntas: o scraper pegando o conteúdo completo do chat, o MyActivity.html preenchendo timestamp e título por URL.

**11h37**: *"ta, esse foi do hello.marlonlemes@gmail.com. Agora, vamos rodar no marloonlemes@gmail.com, ok? Bora?"*. Duas contas gmail; cada uma virou uma rodada. **11h59** login conta 2 falhou; **12h00**: *"ta aqui: '/Users/mosx/Downloads/Takeout 2/Minha atividade/Gemini Apps/Minhaatividade.html'"* — uma conta em inglês, outra em português, mesmos dados. **12h03**: *"sim, por favor.. depois quero notabook para cada um deles assim como tem pros outros."*. **12h07**: *"Qeuria separado mano.. pq vc juntou?"*. Uma conta, um notebook.

**12h20**: *"queria, esse streamgraph em um notebook proprio, já é possivel/"*. Gemini tinha caído no dataset; dava pra ver tudo que existia até então num gráfico só. **12h43**, olhando o streamgraph: *"legal que, na real o GPT foi o primeiro.. ele iria mudar muito esse grafico.. malditos que nao exportam rapido o negocio pqp"*. O GPT é o mais antigo da lista, desde 2022 — o streamgraph tava incompleto enquanto ele não entrasse.

Da manhã saí com: Gemini de 2 contas no dataset, scraper + match por MyActivity.html documentado, primeiro streamgraph rodando, e a ficha caindo de que sem o ChatGPT tudo tava truncado à esquerda.

### ChatGPT — a gambiarra do bookmarklet

**13h46**, descobri que o ChatGPT não tinha export automático funcionando:

> *"saca que falta o GPT né.. olha essa bosta: [link reddit r/ChatGPTcomplaints] oa caras são muito filhos da puta"*

**14h34**. Mandei pro Claude Code: *"olha o que consegui exportar daquela bosta fazendo gambiarra"* — um `chatgpt_all_conversations.json` no Downloads. Era um bookmarklet num repo público, `Siamsnus/GPT2Claude-Migration-Kit` v2.7. Primeira rodada: 148 conversas, 3.071 mensagens. Faltando muita coisa.

As APIs `/projects` e `/gizmos/discovery/mine` do chatgpt devolviam 404. O bookmarklet fazia DOM scan e achava 5 projetos na barra lateral — Onboarding Smiles, DESIGN ETHICS, MOSx QDA CodeMirror, Teste de Conceito, Portfolio — mas não conseguia entrar neles.

**15h28**: *"mano, os caras fazem a gente entrar em TODOS os projtos, fazer carregar os chets neles e ai funcionou.. QUEM TESTARIA ISSO Hhauahue tamo ai na loucura.. pqp EU PEGUEI RANCO AINDA MAIOR DA OOPENAI"*. Abri cada projeto, um por um, pra os chats carregarem — e aí o bookmarklet raspava.

**15h38**, arquivo `chatgpt_all_conversations_FINAL.json`: 1.159 conversas desde dezembro de 2022. *"eu sabia que ia sair ouro do gpt maldito!"*. **15h42**: *"salva tudo na memory e copie pro desktop a imagem.. junto com um markdown. vou postar lá sim mas quero ver aqui! desde 2022!!!!"*. Postei o relato no reddit e abri a issue #2 no repo do bookmarklet com o workaround documentado.

Dois furos ficaram. Eu tinha deletado conversas ao longo de 3 anos — *"ele perdeu tudo de maio? de onde ele tirou essa data? e eu tenho bem mais projetos"*. E deep research: só 1 conversa veio marcada com `model="research"`.

Na mesma tarde, bati em mais duas paredes. **15h55**: *"o email é esse: hello.marlonlemes@outlook.com (nem lmebrava da existencia, criei pra isso)"* — conta velha do Copilot. **16h02**: *"é.. realmente eles apagaram! :( .. fiz muita coisa ali ia ser mto interessante ter essa porra"*. **16h13**, Perplexity: *"o perplexity tbm enra nos tracados, nem tem como baixar.. ele te deixa baixar chat a chat.. ai sim com opçoes de markdown etc, mas batch nao."*.

Fim da tarde: ChatGPT dentro do dataset via gambiarra, Copilot perdido, Perplexity só chat a chat.

### 28/mar manhã — o plano dos parsers (iridescent)

**9h38** do dia seguinte, nova sessão Claude Code: *"oooopa! o que temos por aqui?"*. **9h40**: *"em termos de sistematização seria os parsers?"* → *"Bora, como vai ser isso, um notebook para cada um depois um consolidador? qual o plano?"*.

**9h43** veio a primeira decisão estrutural: *"pra alguns casos como o gemini e o noteboooklm tem mais de uma conta.. como fica? o mesmo parsers, e tratar o chat como produto separado?"*. **9h44**: *"opção A.. bora nessa.."* — mesma engine de parser, cada conta vira produto separado no dataset.

**9h52**: *"vamos deixar ele por ultimo.. preciso ver o que tem lá pra ver se faz sentido puxar as fontes que foram geradas lá, por exemplo, mas nao sei se ele tem chats salvos.. sabe?"* — NotebookLM ficou pra depois. **9h56**: *"cara, acho que só caminho principal mesmo.. nao tenho habito de abrir branch.."* — sem git branches, tudo no main.

Entre **10h00 e 10h26**, discussão do schema: tool_results, distinção user/system/assistant, thinking como campo separado. **10h16**: *"Ta, e vc ta padronizando o tool_results? ou ali entra um objeto qualquer.. pergunto pq por exemplo usei bem a pesquisa profunda / deep research dessas ferramentas, como eu identfiico isso?!"*. **10h22**: *"Poe uma tabela final consolidada pra eu ver, lá quando tiver misturado ja.. com ubsn exemplos, quero ver a cara que vai ficar a base no final."*.

Entre **10h30 e 10h31**, enquanto o schema estava sendo desenhado na iridescent, colei o mesmo prompt em duas sessões paralelas — codex e gemini_cli: *"Da uma olhada e conehça essse projeto. O que acha dele? qual a sua analise tecnica e conceitual? que tipo de trabalho ee esse?"*.

**10h41**, descoberta: *"Cara, quase pronto, é que descobri que tenho acesso tbm as sessões do Codex e do Gemini CLI! :D acho que poderiamos separar o claude code e tratar eles juntos, o que acha? ja que tem todo o trabalho de descobrir o formato e tals.."*. Três fontes CLI novas entraram na fila, pra depois.

**10h45**, *"sim bora"*: subagents rodando os parsers em série. **10h54** Qwen, **10h56** Perplexity, **10h56** ChatGPT, **10h59** Claude.ai e inventário do NotebookLM, **11h04** Gemini. Fiquei 22 minutos fora — sem interagir, sem corrigir.

**11h07**: *"cria um notebook pra explorar os dados, e eu conserguir visualizar a coisa toda.. as duas bases.. aquele grafico streamgraph muito legal, mas pode propor outros.."*. **11h08** *"EDA"*. Primeiro notebook com tudo junto.

**11h28**: *"Vamos adicionar uma analise aqui que é a seguinte: um comportamento que eu tenho e tive nas ias era mandar um prompt pra todas e ver as respstas de cada um e tals.. Como a gente poderia tentar identificar isso e criar uma feature especifica, sabe? o que acha? entendeu?"*. Comparative prompting virou feature.

**11h36**: *"Mensagens de user com >20 chars: 19697 / Dias unicos: 648 / Dias com mensagens em 2+ plataformas: 187 / Pares com similaridade >= 70%: 863"*. A suspeita virou número: 863 pares no dataset.

**11h45**: *"faria sentido meio que ter ids pra cada eposidio? meio que um agrupador na tabela de sessoes?"* — apareceu a ideia de episódio, pra juntar os chats do mesmo prompt em várias plataformas.

Saí da manhã com plano dos parsers fechado, schema unificado, 5 parsers web rodando em série sem intervenção, 3 fontes CLI na fila, EDA no navegador, e o comparative prompting identificado como feature desde o primeiro dia de dataset unificado.

### 29/mar manhã — o GPT oficial (proud-swimming-sifakis)

**10h16**: *"Cara, o GPT mandou os dados! Mas antes preciso organizar a casa... vamos lá.. nos temos aqui no raw as pastas e tals, ok.. Qero que vc compare esses arquivos raw com os que estão nessa pasta: /Users/mosx/Downloads/IAS [...] Quanto ao zip do gpt, é o que eu baixei ontem a noite, via o email deles.. Mas difere, talvez, dos dados obtidos via extensão do chrome, que foi o [workaround]"*. O export oficial da OpenAI tinha chegado via email na noite do dia 28.

A comparação com o arquivo do bookmarklet mostrou: o export oficial **não tinha conversas**. Só arquivos (Files), imagens do DALL-E, financeiro. 1.133 arquivos, 248MB, zero mensagens de chat. O bookmarklet tinha sido o único caminho pras conversas.

**10h22**: *"pode ter valor sim.. por hora, copia isso então para o nosso proejto aqui, e organiza isso pra não perder."*. Separação: `chrome-extension/` com as 1.159 conversas do bookmarklet, `openai-export/` com os 1.133 arquivos oficiais.

**10h29**: *"legal, já vamos ter em mente que queremos relacionar essa pasta do DALL-E com as conversas.. nós já tinhamos previsto isso?!"*. As 17 imagens do DALL-E do export oficial podiam ser linkadas com as conversas do bookmarklet que as mencionavam. Viraram tabela auxiliar `chatgpt_auxiliary/`.

**10h53**: *"Vamos juntar esses 48 projetos do chatgpt perto da linkagem dos chats do claude.ai. entende? ai fianliza com o episode/topic etc. tudo antes dos CLI.. pq ai a gente mata o pior que é estruturar esses chats externos, as CLI são retro-alimentaddos automaticamente"*.

Essa observação apareceu aqui e ficou: CLI é retro-alimentada automaticamente; web exige trabalho por plataforma.

### 30/mar manhã/tarde — POC do NotebookLM (greedy-wibbling-fiddle)

**10h02**: *"Opa, bom dia! Da uma olhada nesse projeto :D"*. **10h08**: *"Quero fazer uma poc sobre o noteboookLM. vamos testar se é posivel baixar o que existe nos notebooks.. ai a gente ve o que vm, como organizar e tals, oq acha?"*. **10h09**: *"exploratoria pra saber o que da pra pegar."*. **10h11**: *"Roda ai caralho"*.

Três contas de NotebookLM — hello.marlonlemes, marloonlemes, more-design. **10h29**: *"nao sei se vc consegue logar nas 3... talvez essa troca de conta precise ser manual, não? E nesse sentido queria começar pelo mais simples que é o da more, depois marloonlemes e por ultimo o hello"*. **10h33**: *"vc abre o navegador pra mim, mas precisa, nessas trocas, abrir sem a conta, tipo um navegador zerado?! ai eu consigo logar, te aviso, e avc roda.. entendeu?"*.

O fluxo: CC abre browser zerado, eu logo manualmente, CC executa o scraping. Playwright com persistent profile por conta. Primeira conta (more-design) começou tranquila.

A partir da **11h03**, um problema persistente. *"Amigo, pensa aassim.. vc nao precisa clicar no audio pra abrir player nenhum, vai direto na opção de donwload entendeu?"*. O CC ficava clicando nos 3 pontos das fontes (coluna esquerda do notebook) em vez dos 3 pontos dos itens gerados (Studio, coluna direita). **11h13**: *"porra vc ta olhando novamente pros 3 pontos das fonteS!!!!!"*. **11h47**: *"DE NOVO !!!! MAS QUE TEIMOSIA DO CARAAAAAAAALHOOOOO1!!!!! PQ CARALHOS VC TA OLHANDO PROS BOTOES DE 3 PONTOS DAS FONTES"*.

**12h31**, balanço da 1ª conta: *"Áudios/items encontrados 57 / Baixados 39 - pq essa diferença?"*.

**12h33**, 2ª conta (marloonlemes). *"para o proceso, vc t clicando pra gerar novos audios!!!!"* — o CC, em vez de baixar áudios existentes, estava disparando geração de novos dentro do próprio NotebookLM.

**12h37**: *"VOU FALAR SO MAIS UMA PORRA DE VEZ. A LISTA DE ARQUIVOS TODAS ABREM!!!! NAO TEM QUE CLICAR EM PORA DE PAINEL NENHUM, ENCONTRA OS ITENS E VAI NO BOTAO DE 3 PONTOS"*.

Terceira conta (hello) às **13h12** — e o erro voltou. **13h17**: *"GASTEI UMA HROA DA MIHA VIDA ESPERANDO VC VFAZER ACHANDO QUE TAVA CERTO E NAO TAVA"*. **13h19** chamei `/writing-plans` pra forçar um plano estruturado antes de qualquer novo clique.

Mais tarde, **14h15**: *"teem 2 notebooks que são compartilhados, nao tinha mais acesso entende.. pode anotar isso neles.. eu fecvhei a aba pq vc ficou travado na tela, mas deu bom.. os 21 é isso, sem dados lá, no maximo o resulmo padrão qu eele coloca."* — 2 notebooks inacessíveis + 21 sem conteúdo gerado.

No fim dessa sessão: 3 contas coletadas, tool encapsulada no package `notebooklm` (Playwright + CLI `notebooklm login` / `notebooklm download`).

### 30/mar noite — os 3 parsers CLI e a flag de subagents (mutable-sleeping-ember)

**17h40**, depois do code review do projeto: *"Boa! agora, vamos olhar para outra coisa, vamos tentar fazer os parsers e trazer pro projeto o conteúdo do codex e do gemini."*. **17h44**: *"A ideia é que cada um vai vir de um jeito, assimcomo foi feito com os chats/web. aqui seria parecido.. a gente monta o esquema, um de cada, ja visando a consolidação, pegando tudo.. e ai depois junta tudo.. eu só isolei o claude code pq 1) estamos aqui nele, e ele tem milhares de registros, entende?"*.

**18h15**: *"Bora! vai trazer o claude code já então? imagina que amanha quer rodar de novo.. o claude code que é o que mais uso, como ficaria? tem chats em aberto aqui sabe? isso serve para todos, eu to muito mais usando as ferramentas CLI hoje em dia, por isso, ai amanha ja vai ter mais coisa, por exemplo, entende?"*. **18h17**: *"nao seria o caso de manter o que tem e só pegar o que tem novo e incrementar? ou neste momento nao posso deletar nada?"*. A coleta CLI precisava ser incremental — as sessões crescem todo dia.

Os 3 parsers rodaram em série em menos de 40 segundos, via subagents: **18h22:19** Gemini CLI, **18h22:31** Codex, **18h22:56** Claude Code. Live copy de `~/.gemini/tmp/`, `~/.codex/sessions/`, `~/.claude/projects/` → `data/raw/` → parser → parquet.

Logo depois apareceu o tema que ia precisar de decisão: os subagents do Claude Code. **18h26**: *"vamos olhar pro subagentes logo.. qual é os tradeoffs, ganhos etc.. sera que polui, ou informa algo? queria uma disucssão aprofundada antes de decidir"*. **18h40**: *"ta.. mas estranho, o parent fica null? entao pra entender as conversas é entre eu e o subagente?"*.

**18h43**: *"acho que tem que separar mesmo, humano + IA e IA+Ia.. ai separa bem.. se eu quiser entender o detalhe daquela thread, eu teria que fazer um drill down.. mas separar me parece mais adequado, tipo, se vc ver o grafico de conversas é isso que ocorre: distrorção.. mUITA conversa, mas nem foi eu de fato.. tipo o que ta rolando aqui em muitos momentos, sabe? mas pra isso precisa ter um flag no parent"*.

Essa foi a decisão de criar o campo `interaction_type`: `human_ai` pra sessões iniciadas por mim, `ai_ai` pra subagents (com `parent_session_id` apontando pro parent). Sem a flag, o streamgraph ia distorcer — muita conversa contada como minha, mas era o CC chamando subagent.

No fim da noite: 3 parsers CLI rodando via `scripts/copy_cli_data.py` incremental, campo `interaction_type` no schema, e os registros das três ferramentas CLI entrando no dataset.

### Manual Saves — o que escapou ao pipeline (Fase 3, 31/mar)

Quando olhei o filesystem em 31/mar, achei 3 grupos de texto que nenhum parser do pipeline tinha pegado — nem os exports oficiais, nem os scrapers, nem as live copies do CLI.

**Grupo 1: comparative prompting em TXT (dez/2025).** 5 arquivos únicos com o mesmo prompt — análise de clustering de ~91k mensagens do WhatsApp — enviado a 4 AIs em 6/dez/2025, copiado manualmente pro filesystem: `CLAUDE.txt`, `GEMINI-hello.txt`, `GEMINI-marlooon.txt`, `GPT.txt`, `QWEEN.txt`. Três pastas diferentes com o mesmo conjunto de 5 arquivos, byte-idênticos. Outro caso do comportamento que o pipeline já tinha identificado como feature — só que esse ficou fora do dataset porque foi copypaste manual pros `.txt`, sem passar por export.

**Grupo 3: 3 sessões de terminal pre-pipeline (fev-mar/2026).** Antes do parser de Claude Code existir, eu já tinha salvado à mão algumas sessões CC importantes em `.txt`: o backup de perfil de 8/mar, o scaffold do Archaeologist de 9/mar, o archaeologist-sources de 9-10/mar. Esses acabaram tendo overlap com o JSONL que o parser pegou depois — mas dois (#37 e #42 do inventário) não têm `conv_id` correspondente porque o JSONL nunca foi copiado da pasta local antes de ser apagado.

**Grupo 4: 21 clippings Obsidian (mai-nov/2025).** Conversas salvas via extensão oficial do Obsidian no Chrome, como `.md` com frontmatter YAML. 1 Claude.ai (já estava no dataset via export) + 20 ChatGPT novos. **18 dos 20 ChatGPT caem no gap jul-set/2025** — período em que eu tinha deletado conversas do chatgpt, e o bookmarklet da gambiarra não achou mais. Os clippings feitos na época são exatamente o que o bookmarklet depois não encontrou.

O ponto dessa fase: 18 dessas conversas **só existem aqui**. Se eu não tivesse usado a extensão Obsidian naquele semestre, esse pedaço do histórico ChatGPT estaria perdido pra sempre.

Doc completo em `docs/research/inventario-txt-filesystem.md` com linkagem por `conv_id` pras duplicatas já no dataset e flag `[new]` pras 20 que precisam ser parseadas. Parsers próprios pra cada formato.

### Fim da Parte II — o que essa semana de coleta mostrou

Sete dias entre o `/init` (26/mar 14h26) e o inventário dos manual saves (31/mar) bastaram pra passar por 10 plataformas e mais de 190 mil mensagens. O que ficou registrado:

As soluções caíram em cinco tipos. Export oficial que funciona: Claude.ai, Qwen, DeepSeek. Export oficial parcial: ChatGPT — veio zip de 248MB sem as conversas, só files e DALL-E. Adaptação de open-source: também ChatGPT, via `GPT2Claude-Migration-Kit`, com workaround dos projetos reportado de volta na issue #2. Código próprio: Gemini, NotebookLM (Playwright com human-in-the-loop) e os 3 parsers CLI (copy + JSONL). Manual: Perplexity (chat-a-chat) e os 3 grupos da Fase 3.

CLI e web estão em mundos diferentes. As CLI são retro-alimentadas automaticamente — uma função de `copy_cli_data.py` mais um parser, tudo incremental, sem login, sem scraping. Web é combate plataforma por plataforma.

Onde existe API pública ou export nativo funcional, o caminho é curto. Onde não existe, vira engenharia reversa de HTML ou bookmarklet de terceiro. A diferença não é técnica, é política: OpenAI com export quebrado por 6 semanas, Google Takeout do Gemini truncando o conteúdo, Microsoft apagando o Copilot inteiro. Cada plataforma decidiu o que me deixa levar embora.

Mesmo com automação, sempre sobra trabalho humano. Login manual em 2 contas Gemini e 3 contas NotebookLM. Abrir um a um cada projeto do ChatGPT pra o DOM carregar. Chat-a-chat no Perplexity. A automação não elimina o humano — distribui.

E teve perda que não volta. Copilot evaporou. Conversas deletadas do ChatGPT nos últimos 3 anos estão fora. 18 de 20 clippings Obsidian do gap jul-set/2025 sobreviveram porque eu tinha salvado à mão na época — se não tivesse, esse pedaço estava perdido pra sempre.

A coleta fechou em 31/mar. O que vem a seguir é outro trabalho: padronizar, categorizar, analisar.

---

## Notas pra compilação (mesmo conteúdo do fechamento, em forma de bullets)

> As observações abaixo são o mesmo conteúdo da coda *"Fim da Parte II"* acima, em forma estruturada. Mantidas como referência rápida.

Seis observações cruas tiradas do mapeamento de plataformas feito em 14/abr/26 (dataset 27/mar-14/abr + memória do projeto):

1. **Cinco tipos de solução emergem**: (a) export oficial funciona — Claude.ai, Qwen, DeepSeek; (b) oficial parcial — ChatGPT (só files/DALL-E, conversas não); (c) adaptação de open-source — ChatGPT via GPT2Claude Migration Kit; (d) código próprio — Gemini, NotebookLM (Playwright scraper) + Claude Code, Codex, Gemini CLI (copy+parse de JSONL local); (e) manual — Perplexity, clippings Obsidian, copypaste.

2. **Assimetria CLI vs web é gritante**. CLI grava em disco automaticamente — zero fricção, só copy + parser. Web é combate plataforma-por-plataforma. Citação: *"as CLI são retro=alimentaddos automaticamente"* (29/mar 10:53).

3. **Ausência de API pública é o divisor**. Onde tem export nativo funcional é caminho curto. Onde não tem (Gemini, NotebookLM) é engenharia reversa de HTML Angular. Onde oficial tá capenga (ChatGPT) é bookmarklet de terceiro.

4. **Política da plataforma fica visível no dado**. OpenAI com export quebrado por 6 semanas exigiu LGPD + bookmarklet. Google Takeout do Gemini vem truncado e sem link do chat. Microsoft apagou o Copilot. Padrão deliberado, não acidente.

5. **Sempre sobra trabalho humano**. Login manual em 2 contas Gemini, 3 contas NBLM. Abrir cada projeto ChatGPT pra DOM carregar. Perplexity chat-a-chat puro. Automação não elimina o humano — distribui.

6. **Devolução pro open-source**. Issue #2 no repo do GPT2Claude documentando o workaround dos projetos. Consumo + adaptação + contribuição.

**Perdas irrecuperáveis registradas**: Copilot evaporou; conversas deletadas do ChatGPT nos últimos 3 anos não voltam; 18 de 20 clippings Obsidian caem num gap jul-set/2025 que o bookmarklet não pegou.

---

## Notas sobre o rascunho

- **Voz**: 1ª pessoa (regra `feedback_first_person_voice`)
- **Vocabulário**: palavras do Marlon em citação direta e nas passagens descritivas. Evitadas expressões IA-cunhadas como "3 gestos", "catalisador", "infraestrutura mental"
- **Horários**: todos em BRT (pós-fix de timezone 13/abr)
- **Sessões recuperadas**: o 24/fev 18:10 só apareceu no dataset após o fix de órfãs CC (ver `docs/research/timezone-fix-historico.md`)
- **Separação conceitual/técnico**: intenção do Marlon é manter mas organizar. Definição final pendente.
