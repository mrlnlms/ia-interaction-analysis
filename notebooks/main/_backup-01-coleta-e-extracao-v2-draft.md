# 01 — Coleta e Extração (v2 draft)

Esboço de reestruturação baseado na revisão crítica + discussões de 13/abr.

---

## Problema central do v1

O notebook atual mistura duas vozes: **desenvolvedor** (parser resolve tree traversal, format_version 7, `content_list[].content`) e **pesquisador** (autoetnografia, recursividade, arqueologia de si mesmo). O leitor não sabe se está lendo documentação técnica ou narrativa de pesquisa.

Além disso, a seção "Contexto" abre com "Este é um estudo longitudinal N=1" — mas a seção de Objetivo mostra que essa frase não existia no dia 1. O resultado final aparece como premissa.

## Separação proposta

Baseado na conversa de hoje cedo (sessão `2f40d5df`), a distinção natural é:

### 1. Precursores (jan–25/mar 2026) — comportamento que virou dado

Chats soltos, reflexões, comparative prompting, /insights, post LinkedIn. Na época, não eram "do projeto" — o projeto nem existia. Foram resgatados retroativamente como dados quando o pipeline foi montado.

**Insight da conversa de hoje:** "Essa é a pergunta... estou eliminando o que é de fato o projeto daquilo que são dados resgatados e alocados aqui, entende?"

### 2. Projeto técnico (26/mar →) — engenharia de dados

Pipeline, parsers, schema, DuckDB, merge. Primeiro commit: 26/mar. O desafio de cada plataforma exportar diferente. A frustração com OpenAI. A engenharia reversa do Gemini e NotebookLM.

### 3. Enquadramento (26–27/mar) — pesquisa co-construída

"Longitudinal seria correto dizer?" → autoetnografia, CA, HAI, N=1. Construído em 48h de diálogo com múltiplas AIs. O objeto de estudo contém a gênese do estudo.

### 4. Categorização (abr →) — trabalho misto

PG, topics, entity hierarchy, dissecação das órfãs, Sankey como método. Nem puramente técnico nem puramente interpretativo — é codificação qualitativa operacionalizada em código.

---

## Proposta de estrutura v2

### Seção 1 — O que é este projeto (neutro, sem "longitudinal N=1")

Abertura sem usar o resultado final como premissa. Algo como:

> "Este projeto reúne ~3 anos de conversas com inteligências artificiais — uma pessoa, múltiplas plataformas, ~5.000 conversas. O que começou como curiosidade virou infraestrutura de dados, e a infraestrutura virou estudo."

### Seção 2 — As sementes (cronológico, precursores)

O projeto não começa em 26/mar. Começa com **3 gestos recorrentes** que aparecem nos dados meses antes:

**Gesto 1 — Preservação (mai/2025 →).** O pesquisador salva chats que considera importantes no filesystem. 21 clippings Obsidian (mai-nov/2025), 5 copypastes de comparative prompting (dez/2025), 3 sessões de terminal Claude Code (fev/2026). Na época não era "coleta de dados" — era "não quero perder isso". Retroativamente, são os Manual Saves do pipeline.

**Gesto 2 — Auto-representação (nov/2025 →).** Perguntar à AI "o que você sabe sobre mim?" e comparar entre plataformas. Aparece em nov/2025 no Claude.ai ("Mapeando meu perfil cognitivo"), jan/2026 no ChatGPT ("Te conheço pelos padrões"), fev/2026 de novo no Claude.ai, e culmina em 8/mar com backup explícito do perfil em 5 plataformas ("me entregue TUDO"). A curiosidade sobre como AIs te representam é precursora direta da pergunta do projeto ("o que ~3 anos de conversas revelariam?").

**Gesto 3 — Comparative prompting (dez/2025 →).** Mesmo input distribuído por múltiplas AIs. Aparece nos copypastes de dez/2025 (clustering WhatsApp → 4 AIs), no post LinkedIn de fev/2026 (/insights → 6 AIs), e nos backups de perfil de mar/2026 (mesmo prompt → 5 plataformas). Sem saber, o pesquisador estava repetindo um gesto que viria a ser um dos 10 padrões analíticos do projeto (863 pares detectados no dataset completo).

**O catalisador:** /insights do Claude Code (13/fev/2026). O recurso mostra que é possível olhar pro próprio histórico e extrair padrões. A pergunta que ficou: "se o Claude Code faz isso com o histórico dele, imagina se eu pudesse fazer pra todas as plataformas?" O post LinkedIn de 25/fev é a tentativa de articular essa ideia — e o fato de ter sido refinado em 6 AIs simultâneas é o gesto 3 em ação.

**A infraestrutura mental:** entre out-dez/2025, o projeto WhatsApp (pipeline Python + Quarto pra analisar conversas 1-a-1) montou o repertório técnico e plantou a ideia de que *conversa é dado analisável*.

Nenhum desses gestos era "projeto". Eram comportamentos que, retroativamente, viraram dados e padrões analíticos. O projeto não inventou esses gestos — formalizou o que já existia.

**Tom:** narrativo, usa dados do dataset como evidência. Os 3 gestos podem ter queries ao vivo mostrando as datas e conversas reais.

### Seção 3 — O projeto nasce (26/mar)

A primeira sessão. A pergunta hesitante. DuckDB sugerido. Scaffold em um dia.

**Separar em dois sub-blocos:**

**3a. "Quero fazer, mas preciso dos dados"** — o desafio técnico de obter os dados. Cronologia da coleta (26-30/mar). Frustração OpenAI. Gemini sem export. NotebookLM engenharia reversa.

**3b. "Isso tem nome na academia?"** — o enquadramento que emergiu ao longo da primeira semana, em múltiplas sessões e plataformas:

**Dia 1 (26/mar) — a intuição hesitante.** Na sessão `golden-sprouting-clock` (Claude Code):
> User: *"Quase que um estudo, longitudinal seria correto dizer?"*
> Claude Code: *"Um estudo longitudinal é exatamente o termo certo."*

Na mesma sessão, o Claude Code pesquisou Conversation Analysis (Sacks, Schegloff, Jefferson), Human-AI Interaction (Morris, Liao, Amershi), e compilou o primeiro rascunho da fundamentação teórica. Design de pesquisa e infraestrutura técnica nasceram na mesma conversa.

**Dia 2 (27/mar) — a formulação cristaliza.** Sessão `dazzling-napping-tiger` (Claude Code):
> *"Um estudo autoetnográfico quantitativo da sua própria interação com AIs. N=1, longitudinal (~2 anos), multi-plataforma (6+ ferramentas), com ~172k mensagens."*

E avaliou: *"Já vi algo parecido? Não nessa escala e abordagem."*

No mesmo dia, conversa dedicada no Claude.ai (*"Estudo autoetnográfico longitudinal sobre interação humano-IA"*). O pesquisador trouxe a síntese dos 4 pilares (Personal Informatics, Autoetnografia, Longitudinal N=1, Conversation Analysis). O Claude.ai devolveu: *"o que você não tem é nomenclatura formalizada. A intuição teórica já está no projeto"* — e mapeou pra Gênese Instrumental (Rabardel, 1995), Autobiographical Design (Neustaedter & Sengers, 2012), autotechnography (Wakkary/Desjardins).

Nesta conversa, o pesquisador mencionou ter lido um paper de CHI que diferencia autoetnografia, autotecnografia e design autobiográfico: *"daria pra entrar quase que como 3 tipos de projeto né"*. E narrou a conexão com o plugin Qualia Coding e o projeto Archaeologist — artefatos que precedem o projeto mas que retroativamente são instâncias do mesmo fenômeno.

**Dia 3 (28/mar) — a regressão infinita.** Sessão `d086aec5` (Claude Code, 40 menções a autoetnografia). O pesquisador articulou explicitamente:

> *"Meu ponto é 1) dar contexto/motivação para o produto final, 2) dentro de uma perspectiva de estudos autoetnográficos, teriam alguns tipos: Autoethnography — método de pesquisa em primeira pessoa (...) Autobiographical Design — cunhado por Neustaedter & Sengers (2012) (...) Autotechnography (...)"*

O Claude Code respondeu:

> *"Este projeto inteiro é simultaneamente: (1) Autobiographical Design — você é designer-usuário do plugin Qualia Coding, (2) Autotechnography — como as AIs moldaram seu processo intelectual, (3) Autoethnography — a trajetória pessoal é o dado, (4) E agora, meta-autoetnografia — você está usando AI pra reconstruir como usou AI pra construir conhecimento."*

E no fechamento:

> *"Conversar com AI sobre conversar com AI sobre conversar... turtles all the way down."*

A mesma sessão documentou o achado de data portability como "ouro etnográfico" — a frustração real com a OpenAI era ao mesmo tempo obstáculo técnico e dado de pesquisa.

**Sessões posteriores — o enquadramento se estabiliza.** Ao longo de abril, a dimensão autoetnográfica reaparece organicamente durante o trabalho técnico:

- **6/abr** (sessão `a6460712`, categorização de topics): ao classificar conversas, o pesquisador hesita — *"self-reflection, ou autoetnografia... a que existir já"* — mostrando que a fronteira entre dado e análise se dissolve quando o pesquisador categoriza o próprio corpus.

- **10/abr** (sessão `f673f716`, dissecação nb14): a reflexão sobre "arqueologia de si mesmo" aparece durante a leitura individual de conversas órfãs. Cada conversa que o pesquisador investiga é uma conversa que ele mesmo teve — categorizar não é neutro, é releitura da própria trajetória.

- **10/abr** (sessão `46e36834`, review dos notebooks): a discussão sobre "PG como scaffolding", "Sankey como método", e as 5 camadas de natureza distinta do pipeline → o pesquisador articula que parsing é técnico mas categorização é codificação qualitativa.

**O insight recursivo:** a frase *"estudo longitudinal N=1 de interação humano-AI"* não existia pronta — foi co-construída ao longo de uma semana de diálogo entre o pesquisador e múltiplas AIs. O enquadramento teórico do estudo sobre interação humano-AI foi ele próprio construído *por meio de* interação humano-AI. O objeto de estudo contém a gênese do estudo.

### Seção 3c — O que a fundamentação teórica revela (docs existentes)

Dois documentos de pesquisa foram produzidos ao longo do projeto e são relevantes pra contextualizar o nb 01:

**`docs/research/fundamentacao-teorica.md`** (escrito 26-28/mar, expandido depois):

- **Design misto:** o projeto combina eixo longitudinal (evolução ao longo de ~3 anos) com recortes transversais (Claude vs ChatGPT vs Qwen num dado período). Na literatura: "mixed-design" ou "design longitudinal com comparações transversais".
- **Personal Informatics (Li, Dey & Forlizzi, 2010):** modelo de 5 estágios — preparation, collection, integration, reflection, action. O projeto viveu exatamente essas etapas, na mesma ordem.
- **Lacuna na literatura:** "todos os estudos longitudinais de HAI encontrados são experimentais (uso instruído), curtos (3-4 semanas) e mono-plataforma. Não há estudos naturalísticos, de longa duração, multi-plataforma ou N=1 com dados de uso real espontâneo." — Esse posicionamento no gap é o argumento mais forte do projeto.
- **Autoetnografia já aplicada a AI (2024-2025):** Wang (2025), Panke (2025), HAI 2024 — pesquisadores já fazem autoetnografia com LLMs, mas nenhum com ~5.000 conversas em 13 fontes ao longo de 3 anos.
- **Tabela de posicionamento (seção 4.1):** contraste direto — experimental vs naturalístico, 3-4 semanas vs 3.3 anos, uma plataforma vs 13, dezenas de participantes vs N=1. A contribuição é clara: profundidade sobre amplitude, dados reais sobre dados instruídos.
- **Perguntas-guia:** "a pergunta definitiva deve emergir do EDA — os dados revelam o que vale perguntar." Coerente com o caráter exploratório do projeto.

**Incorporar no nb 01:** a lacuna na literatura e o posicionamento (tabela de contraste) são poderosos e devem entrar na seção de Objetivo. O modelo de Personal Informatics pode ser mencionado na Motivação (o pesquisador estava no estágio de "preparation" sem saber). O resto fica como referência linkada.

**`docs/research/metodologia-categorizacao-granularidade-assimetrica.md`** (escrito 10/abr):

Este doc é sobre a etapa de **categorização** (posterior à coleta) — não entra no nb 01. Mas dois trechos são relevantes como evidência de que a dimensão autoetnográfica atravessa todo o projeto, não só a fundamentação:

- **"Categorizar o próprio corpus não é neutro — é arqueologia de si mesmo."** Decisões de agrupamento refletem como o pesquisador vê hoje a relação entre projetos passados. Isso muda a natureza do inventário.
- **"A co-ativação funcionou como memória distribuída: eu trazia memória episódica (lembrar que VoeBiz é Smiles), a IA trazia memória de contexto estendido (ler 17 convs e notar padrões), o filesystem trazia evidência arqueológica (sources dos notebooks, datas, paths). Nenhuma dessas três sozinha teria fechado o inventário."** — O método real não foi "humano usa IA como ferramenta" — foi "humano e IA formam sistema cognitivo". Isso é instância do fenômeno que o estudo documenta.

**Incorporar no nb 01:** uma nota no fechamento dizendo que a dimensão autoetnográfica não se limita ao enquadramento — aparece no trabalho prático de categorização, e o doc de metodologia registra isso em detalhe.

### Seção 4 — As fontes (referência técnica, tom de documentação)

Mapa Mermaid + tabela de volume. Cada fonte com:
- **Como foi obtido** (método, dificuldade)
- **O que chegou** (números ao vivo do DuckDB)
- **O que se perdeu** (lacunas)

**Mudanças vs v1:**
- Agrupar DeepSeek + Qwen + Perplexity como "Fontes menores — export direto" (não diluir o ritmo)
- Agrupar Codex + Gemini CLI como "Outras CLIs" (depois do Claude Code)
- Mover detalhes de implementação do parser (tree traversal, `fragments[].type`, etc.) pra fora — vai pro notebook 02 sobre padronização
- Manter: ChatGPT (drama), Claude.ai (projetos), Gemini (scraper), NotebookLM (mais complexo), Claude Code (dominante)

### Seção 5 — Resultado da coleta

Números finais. Gancho pro próximo notebook (padronização/pipeline).

### Seção 6 — Nota meta (autoetnográfica)

Breve parágrafo reconhecendo que este documento já é instância do fenômeno que estuda: a narrativa da coleta foi co-construída entre pesquisador e AI, usando os dados do próprio dataset como evidência. "Turtles all the way down."

---

## O que SAI do nb 01 e vai pra outros notebooks

| Conteúdo | Destino |
|---|---|
| Detalhes de implementação dos parsers (tree traversal, content blocks, edge cases) | 02 — Padronização (pipeline técnico) |
| Schema unificado, mapa ER das tabelas | 02 — Padronização |
| Enrichment (project_group, topics, entity hierarchy) | 03 — Categorização |
| Sankey como método, granularidade assimétrica | 03 — Categorização |
| Fundamentação teórica completa | Link pra `docs/research/fundamentacao-teorica.md` |
| Metodologia da dissecação | Link pra `docs/research/metodologia-categorizacao-granularidade-assimetrica.md` |

---

## Comparação v1 vs v2

| Aspecto | v1 (atual) | v2 (proposta) |
|---|---|---|
| Abertura | "Estudo longitudinal N=1" (resultado como premissa) | Neutro, sem usar o enquadramento final |
| Motivação | 3 sementes (correto) | Expandido com precursores datados do dataset |
| Enquadramento | Seção separada com citações (bom) | Mantém, mas como sub-bloco do "projeto nasce" |
| Cronologia | Seção própria (bom, mas repete motivação) | Integrada no fluxo narrativo |
| Fontes menores | Cada uma com seção própria (dilui ritmo) | Agrupadas |
| Detalhes de parser | Misturado na narrativa | Movido pro nb 02 |
| Tom | Oscila dev/pesquisador | Separado: narrativa (seções 1-3) + referência (seção 4) |
| Fechamento | Enterrado no bloco de código | Texto visível + nota meta |

---

*Draft de 13/abr/2026. Discutir com o pesquisador antes de implementar.*
