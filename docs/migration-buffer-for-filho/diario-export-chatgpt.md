# Diário de campo: exportação de dados do ChatGPT

**Data:** 27 de março de 2026
**Contexto:** Tentativa de exportar dados do ChatGPT para estudo longitudinal de interação humano-AI

---

## A frustração inicial

O export oficial da OpenAI está quebrado desde 13 de fevereiro de 2026. Não é só comigo — um thread no r/ChatGPTcomplaints documenta múltiplos usuários enfrentando o mesmo problema: exports que nunca chegam, arquivos corrompidos, suporte que fecha tickets sem resolver.

Minha reação imediata: raiva. "Que lixo de plataforma que não consigo fazer download das minhas conversas aqui!!! Melhorem seus lixo" — foi literalmente a primeira mensagem que mandei no ChatGPT quando tentei exportar. A ironia de reclamar COM a plataforma SOBRE a plataforma não me escapou.

## O workaround

Encontrei o GPT→Claude Migration Kit v2.7, um bookmarklet open-source (Siamsnus/GPT2Claude-Migration-Kit) que usa as APIs internas do ChatGPT para extrair conversas. Primeira rodada: 148 conversas, 5 projetos. Parecia ok.

Mas eu tenho muito mais projetos. A ferramenta não estava encontrando eles.

## A descoberta: 87% dos dados invisíveis

O problema: a OpenAI desativou as APIs de descoberta de projetos (`/backend-api/projects` e `/backend-api/gizmos/discovery/mine` retornam 404). A ferramenta dependia dessas APIs. Os projetos que não estão fixados no sidebar ficam num dropdown "More" que não carrega os dados no DOM até você clicar em cada um.

Solução: entrar manualmente em cada um dos 30+ projetos para forçar o carregamento. Resultado:

| | Primeira tentativa | Após workaround |
|---|---|---|
| Conversas | 148 | **1.159** |
| Projetos | 6 | **48** |
| Mensagens | ~3.000 | **19.173** |
| Período | mar/2024 | **dez/2022** |
| Tamanho | 10 MB | **50.5 MB** |

**87% dos meus dados estavam inacessíveis** sem o workaround manual.

## A emoção como dado

A raiva não foi passageira. Cada etapa do processo amplificava a frustração:

1. Export oficial quebrado → tentei 9 vezes via app e privacy portal
2. Ferramenta alternativa → funciona parcialmente, pega só o sidebar
3. APIs mortas → OpenAI desativou endpoints que a ferramenta usava
4. Workaround → clicar em CADA projeto manualmente para forçar carregamento
5. Resultado → 22 minutos de download batch para dados que deveriam vir em 1 clique

A frase que mais ressoou durante o processo: "que filhos da puta". Repetida múltiplas vezes. A raiva era direcionada não à dificuldade técnica em si, mas à **assimetria**: entrar na plataforma é trivial, sair com seus dados é uma odisseia.

## Reflexão analítica

### Data portability como teatro de compliance
O botão "Export your data" existe no settings do ChatGPT. Ele satisfaz o checkbox regulatório (GDPR/LGPD). Mas na prática, está quebrado há 6+ semanas e a OpenAI admitiu o problema antes de fechar o ticket sem resolver. A funcionalidade existe como artefato de compliance, não como feature funcional.

### Contraste com outras plataformas
- **Claude.ai**: export funcional, JSON limpo, dados completos
- **DeepSeek**: export direto, formato consistente
- **Qwen**: export simples e funcional
- **Gemini**: sem export nativo, mas dados acessíveis via Playwright + MyActivity
- **ChatGPT**: export quebrado, APIs desativadas, dados presos em projetos não-carregados

A OpenAI é a plataforma com mais recursos, mais usuários e mais investimento — e a pior experiência de data portability.

### Dark patterns (intencionais ou não)
- Projetos que escondem conversas da listagem principal
- APIs de descoberta desativadas sem alternativa
- Sidebar com carregamento lazy que não mostra tudo
- Retenção de 90 dias no Copilot/Bing (dados antigos simplesmente apagados)

Não é possível afirmar se são dark patterns intencionais de retenção ou simplesmente negligência. O efeito prático é o mesmo: friction to exit.

### O papel da comunidade
Sem o GPT2Claude Migration Kit (open-source, feito por um dev independente), esses dados estariam perdidos. A comunidade resolve o que a empresa não resolve — ou não quer resolver.

## Dados técnicos do export final

- **Ferramenta:** GPT2Claude Migration Kit v2.7 (bookmarklet)
- **Formato:** JSON flat (role/content/timestamp/model), format_version 7
- **Conta:** Plus (personal)
- **1.159 conversas, 19.173 mensagens** (7.462 user, 9.446 assistant, 2.265 tool)
- **48 projetos** — incluindo projetos profissionais (Sicredi, Dasa, InDrive, Eduzz, Caju, ESPM, etc.)
- **20 modelos** — de text-davinci-002 (GPT-3.5, dez/2022) a GPT-5-4-thinking (mar/2026)
- **Período:** dezembro de 2022 a março de 2026
- **Zero erros** no export final
- **Tempo total:** ~3 horas entre tentativas, workarounds e download final

## Epílogo: Microsoft Copilot — dados que já não existem

Ainda no mesmo dia, lembrei que usei o Bing Chat (hoje Microsoft Copilot) em 2023, quando era uma das primeiras formas de acessar GPT-4. Criei uma conta Microsoft especificamente para isso (hello.marlonlemes@outlook.com) — nem lembrava da existência dela.

Ao acessar o Copilot e o Privacy Dashboard da Microsoft: **nada**. Zero histórico. A Microsoft deleta conversas após 90 dias por padrão. Dados de 2023 — possivelmente os primeiros usos de GPT-4 por um usuário comum — simplesmente deixaram de existir. Sem aviso, sem opção de opt-out da deletação, sem export prévio.

Isso é diferente do problema da OpenAI. No ChatGPT, os dados existiam mas estavam trancados atrás de fricção. No Copilot, os dados foram **destruídos**. Não há workaround possível.

## O espectro da (anti-)portabilidade de dados em plataformas de AI

A experiência de exportar dados de 8+ plataformas de AI no mesmo dia revela um espectro claro, dos piores aos mais acessíveis:

### 🔴 Dados destruídos
- **Microsoft Copilot/Bing Chat** — retenção de 90 dias, depois apaga. Sem aviso claro, sem export automático antes da deletação. Dados de 2023 perdidos permanentemente.

### 🟠 Dados existem mas estão trancados
- **OpenAI ChatGPT** — export oficial quebrado há 6+ semanas. APIs de descoberta de projetos desativadas (404). 87% dos dados invisíveis sem workaround manual extremo. Precisou de ferramenta open-source de terceiro + 3 horas de trabalho.

### 🟡 Sem export nativo mas dados acessíveis
- **Google Gemini** — nenhum botão de export. Mas dados acessíveis via Playwright scraper + Google MyActivity para timestamps. Requer engenharia, mas os dados estão lá.
- **NotebookLM** — mesmo padrão Google. Sem export, mas scrapeable.

### 🟡 Export individual mas sem batch
- **Perplexity** — permite exportar chat a chat (Markdown, etc.), mas sem opção de export em massa. Com 78 threads, precisou de scraper custom via Playwright.

### 🟢 Export funcional
- **Qwen** — export direto, formato consistente, funciona.
- **DeepSeek** — export direto, JSON com mapping tree, funciona.
- **Claude.ai** — export funcional, JSON limpo, dados completos. Um clique.

### Observações

1. **Não há correlação entre tamanho da empresa e qualidade do export.** As maiores (Microsoft, OpenAI, Google) são as piores. As menores/mais novas (DeepSeek, Qwen) simplesmente funcionam.

2. **O export como dark pattern de retenção.** Mesmo que não seja intencional, a fricção para sair funciona como lock-in. Um usuário comum jamais conseguiria o que fiz hoje com o ChatGPT — são necessários conhecimentos técnicos, ferramentas de terceiros e horas de trabalho.

3. **A comunidade open-source como contrapeso.** GPT2Claude Migration Kit, Playwright scrapers, browser extensions — a portabilidade real vem da comunidade, não das plataformas. O ciclo é: frustração individual → fórum (Reddit) valida que o problema é sistêmico → dev independente cria ferramenta open-source → issue tracker documenta edge cases → próximo usuário encontra e contribui de volta. Esse ciclo de reciprocidade não existe no ecossistema corporativo. A solução veio de um encadeamento Reddit → GitHub → Claude Code → de volta ao GitHub com o workaround documentado.

4. **Destruição silenciosa de dados (Microsoft) é o pior cenário.** Pior que trancar é apagar. Pelo menos dados trancados podem ser resgatados com esforço. Dados deletados são irrecuperáveis.

5. **Implicação para pesquisa.** Qualquer estudo longitudinal de interação humano-AI depende da boa vontade (ou incompetência explorável) das plataformas. Isso é uma limitação metodológica estrutural do campo.

6. **A ferramenta imbricada no objeto de estudo.** Todo este processo — debugar o bookmarklet, testar scripts no console, analisar os dados, documentar a experiência — foi feito com Claude Code (AI) como ferramenta. Uma AI ajudando a extrair e analisar dados da interação com outra AI. E isso aconteceu de forma tão natural que ficou quase transparente: não houve momento de "agora estou usando AI pra estudar AI", simplesmente fluiu como ferramenta de trabalho. A imbricação ferramenta-objeto é um dado etnográfico em si. O pesquisador não está fora do sistema que estuda — está usando o sistema pra estudar o sistema. Isso não é um viés a ser eliminado, é uma condição constitutiva da autoetnografia digital.

7. **A explosão do Claude Code como dado autoetnográfico.** O streamgraph mostra a transformação visualmente: de jan/2023 a out/2024, ChatGPT sozinho, poucas conversas por semana — interação de pergunta-resposta, ritmo humano. A partir de nov/2024, Claude.ai aparece e cresce rápido. Em fev/2026, Claude Code explode o gráfico — centenas de sessões por semana. Não é aumento de uso, é mudança de natureza: de consulta pontual pra co-produção contínua. O tempo comprimiu. E o gráfico que documenta essa transformação foi ele próprio produzido dentro dessa transformação (turtles all the way down — regressão infinita onde a ferramenta de pesquisa é o objeto de pesquisa, e o ato de pesquisar gera mais dados do fenômeno estudado). Na autoetnografia isso não é viés, é condição constitutiva.

8. **Validação coletiva como motor da ação individual.** Sem o thread do Reddit, a frustração com o export ficaria como problema individual — "deve ser algo na minha conta". O fórum validou que o problema era sistêmico, o que deu coragem (e raiva) pra buscar alternativas. A emoção coletiva da comunidade funcionou como drive: não era só "quero meus dados", era "esses caras são filhos da puta e a gente merece melhor". A indignação compartilhada é combustível pra ação.

## O padrão geopolítico da portabilidade

Ontem (26/mar) exportei DeepSeek, Qwen, Claude.ai, Perplexity, Gemini. Hoje (27/mar) o ChatGPT. O contraste entre os dois dias é brutal e revela um padrão que não parece acidental:

**Empresas chinesas (DeepSeek, Qwen):** Export direto, JSON, sem fricção. "Toma teus dados." Pode ser estratégia de mercado — facilitar entrada pra competir com incumbentes — mas o efeito prático é respeito ao usuário. Sem migué.

**Anthropic (Claude.ai):** Export limpo, um clique, dados completos. E a ironia: todo o processo de hoje — debugar bookmarklet, testar scripts, analisar dados, documentar a experiência de sair do ChatGPT — foi feito com Claude Code. O produto deles sendo usado pra documentar a dificuldade de sair do concorrente. A transparência parece posicionamento genuíno, não acidental.

**Google (Gemini, NotebookLM):** Não oferece export nativo mas também não esconde os dados. Estão lá, acessíveis se você souber fuçar (Playwright + MyActivity). Coerente com o modelo deles — seus dados são o produto, mas pelo menos deixam você ver.

**OpenAI (ChatGPT):** A maior, a mais financiada, a que mais fala de "safety" e "alignment" — e a pior experiência de portabilidade. Export oficial quebrado há 6+ semanas, APIs de projetos desativadas, 87% dos dados invisíveis sem workaround extremo. 3 horas de trabalho pra algo que deveria ser 1 clique.

**Microsoft (Copilot/Bing Chat):** Apaga em 90 dias. Dados de 2023 — potencialmente os primeiros usos de GPT-4 por um usuário comum — destruídos permanentemente sem aviso claro.

### A inversão da narrativa de confiança

Isso inverte a narrativa dominante sobre "trustworthy AI". Pelo critério mais básico de confiança — devolver seus dados quando você pede — as empresas chinesas e a Anthropic ganham de lavada. A OpenAI, que se posiciona como guardiã da segurança em AI, não consegue entregar um ZIP. A Microsoft, que fala de "responsible AI", simplesmente apaga seus dados.

O dia anterior (tudo fluiu) versus este dia (3 horas de inferno) conta essa história com nitidez. A diferença não é técnica — exportar um JSON é trivial. A diferença é de valores.

## Notas para análise futura

1. Cruzar timeline do ChatGPT com outras plataformas — o gap de mai/2024 a out/2025 provavelmente coincide com migração para Claude
2. Early uses (dez/2022) são registro raro de interação com LLMs pré-GPT-4
3. A evolução de modelos usados (davinci → 4o → 5 → research → agent) mapeia mudança no tipo de interação
4. 48 projetos = portfólio profissional completo de uso de AI em UX Research
5. Experiência de export é caso documentado de assimetria de poder plataforma-usuário
6. Espectro de portabilidade é achado empírico original — mapear formalmente com critérios (tempo, completude, esforço técnico, ferramentas necessárias)
7. Dados do Copilot/Bing Chat (2023) perdidos permanentemente — registrar como lacuna metodológica
8. **Investigar políticas da OpenAI nas últimas 6 semanas** — o que mudou internamente? Reestruturações, mudanças de política de dados, pressões regulatórias, movimentos de mercado (IPO? parcerias? litígios?) que possam explicar por que o export quebrou exatamente agora e por que as APIs de projetos foram desativadas. Correlacionar timeline de decisões corporativas com a degradação da portabilidade. Não parece acidental — inferir se é negligência, priorização consciente ou efeito colateral de outra mudança
