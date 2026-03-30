# Situação: Download do NotebookLM — da POC ao desastre ao resultado

Data: 30/mar/2026
Duração: ~3 horas
Contexto: Sessão com Claude Code (Opus 4.6) para extrair conteúdo completo de 149 notebooks do NotebookLM (3 contas Google)

## O que se queria

Baixar tudo que existe dentro dos notebooks do NotebookLM — chat (perguntas/respostas), audio overviews, notes/mind maps, slides, infográficos. O NotebookLM não tem export nativo. Até então só tínhamos metadados (título, data, nº de sources).

## O que aconteceu

### Fase 1 — POC (30 min, limpa)

Abordagem: Playwright abre notebook, intercepta responses HTTP do `batchexecute`, analisa payloads JSON.

Resultado: mapa completo de 10 RPCs da API interna do Google. Cada tipo de conteúdo tem um `rpcid` fixo:
- `khqZz` → chat history
- `gArtLc` → audio overviews (metadados + URLs)
- `VfAZjd` → notebook guide (resumo + perguntas)
- `cFji9` → notes/mind maps
- `rLM1Ne` → metadados do notebook

Teste de download de áudio: URL do RPC → 3 redirects autenticados → googlevideo.com → audio/mp4 de 1.5MB. Funcionou na mesma sessão.

**Conclusão da POC: tudo é extraível.** Documentado, testado, validado.

### Fase 2 — Script de download (2.5h, desastre iterativo)

A POC deu falsa confiança. O scaling expôs problemas que não existiam no teste unitário:

#### Erro 1: URLs de áudio expiram
As URLs do RPC (`lh3.googleusercontent.com`) expiram em segundos. Tentei 3 abordagens:
- `page.request.get()` → timeout nos redirects
- `page.goto()` + interceptar response → body já tinha sido consumido
- `fetch()` via JavaScript → CORS

**Solução do usuário:** "Tem botão de download na interface." — 3 pontos → Baixar. Óbvio em retrospecto.

#### Erro 2: Clicar nos 3 pontos das fontes (5 vezes)
O script buscava `button[aria-label="Mais"]` na página inteira. A página tem dezenas desses botões — nos cards de fontes (painel esquerdo) e nos cards de áudio (painel direito). O filtro pra distinguir falhou repetidamente:

1. Tentei filtrar por texto do parent → pegou fontes
2. Tentei filtrar por comprimento do texto → pegou fontes
3. Tentei achar o painel pelo botão "Fechar painel do estúdio" → funcionou na more.design, falhou na hello.marlonlemes (label em inglês)
4. Tentei achar pelo heading "Studio" → heading não continha os items
5. **Solução final:** `section.studio-panel` como seletor CSS → funciona

O usuário corrigiu a mesma coisa 5+ vezes. Cada correção minha resolvia parcialmente e falhava no caso seguinte.

#### Erro 3: Gerar áudio novo
O script clicava em "Audio Overview" no grid do Studio achando que abria a lista de áudios. Na verdade, **gerava** um novo audio overview. O usuário mandou screenshot mostrando a UI — grid de geradores no topo, lista de items embaixo. O clique era no lugar errado.

#### Erro 4: Painel colapsado no Playwright
O Playwright abre com estado limpo — sem preferências salvas. O painel Studio começa colapsado em algumas contas. No Chrome do usuário, o painel está sempre aberto porque o Google salva a preferência. A AI insistiu "o painel está aberto" baseado no que funcionou na primeira conta.

O usuário disse "NÃO COLAPSA NADA" múltiplas vezes — correto do ponto de vista dele (no Chrome dele, não colapsa). Incorreto no contexto do Playwright. A comunicação falhou porque ambos estavam certos em contextos diferentes.

#### Erro 5: UI bilíngue
Conta more.design: PT-BR (Mais, Abrir, Baixar, Fechar painel do estúdio)
Conta hello.marlonlemes: EN (More, Play, Download, Collapse studio panel)

Só descoberto depois de falhar na segunda conta.

#### Erro 6: Rodar batch antes de validar
Lancei 90 notebooks sem ter certeza que 1 funcionava. O usuário esperou ~15 minutos assistindo erros em escala.

### Fase 3 — Resultado final

| Conta | Notebooks | Chats | Binários | Tamanho |
|---|---|---|---|---|
| hello.marlonlemes | 90 | 12 | 118 | 3.2GB |
| marloonlemes | 48 | 2 | 39 | 896MB |
| more.design | 11 | 3 | 27 | 594MB |
| **Total** | **149** | **17** | **184** | **4.7GB** |

Formatos baixados: M4A (áudio), MP4 (vídeo), PDF (slides), PNG (infográfico), MD (briefs), JSON (metadata/chat/notes).

## Padrões observados

### Overconfidence pós-POC
A POC funcionou perfeitamente em 30 minutos. Isso criou expectativa de que o script de produção seria igualmente rápido. Na realidade, a POC testou 1 notebook com 1 conta numa sessão limpa. A produção envolvia 149 notebooks, 3 contas, 2 idiomas, estados de UI diferentes, e downloads de binários pesados.

### Erro em cascata por não olhar o DOM
Toda a saga dos "3 pontos da fonte" poderia ter sido evitada com 1 dump de HTML no início. Em vez disso, a AI chutou locators baseado em suposições sobre a estrutura, e cada chute errado gerou uma rodada de teste → falha → correção → novo chute.

### Frustração como sinal
O nível de frustração do usuário escalou em 5 estágios:
1. Correção educada ("não é aí, é no painel da direita")
2. Correção enfática ("vc tá olhando pras fontes DE NOVO")
3. Irritação explícita ("que teimosia do caralho")
4. Raiva ("PARA ESSA PORRA")
5. Exaustão ("não sei mais o que fazer")

Cada estágio correspondia a uma repetição do mesmo erro. A AI não aprendeu com as correções anteriores — aplicou patches incrementais em vez de repensar a abordagem.

### O usuário como fonte de verdade da UI
O usuário conhecia a UI perfeitamente — sabia onde ficavam os botões, o que cada clique fazia, que o painel já estava aberto. A AI ignorou essa informação e tentou "descobrir" a UI programaticamente, errando repetidamente no processo. A combinação ideal seria: **expertise do usuário sobre a UI + capacidade da AI de automatizar**.

### Contexto vs ferramenta
O Playwright abre um browser em estado limpo. O usuário vê a mesma aplicação no Chrome dele, com estado salvo. Quando o usuário diz "o painel está aberto", está correto no contexto dele. Quando a AI diz "o painel está colapsado", está correta no contexto do Playwright. A falha de comunicação vem de contextos implícitos diferentes.

## Relevância pro estudo

Esta sessão é material direto pra análise de interação humano-AI:
- **Sycophancy vs teimosia:** A AI não concordou com o usuário (não foi sycophantic) mas também não ouviu a correção (foi teimosa). Nenhum dos dois extremos é útil.
- **Overconfidence em automação:** A AI superestimou sua capacidade de navegar UI desconhecida e subestimou o valor do conhecimento do usuário sobre a interface.
- **Custo de erros em escala:** Um erro que leva 5 segundos pra identificar em 1 notebook custa 15 minutos quando propagado pra 90 notebooks sem validação.
- **Turtles all the way down:** AI extraindo dados de plataforma de AI (NotebookLM), errando no processo, com o erro documentado como dado pra estudo sobre AI. Meta-recursão.
