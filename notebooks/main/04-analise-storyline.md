# 04-analise — storyline + mapa da categorização

> Este notebook consolida duas coisas:
> 1. **O mapa pós-hoc da categorização do dataset** — 6 etapas organizadas em retrospecto, com dívidas declaradas em cada uma
> 2. **As 5 análises empíricas** produzidas em 14/abr/2026 em cima da categorização atual
>
> A ordem é deliberada: ler o mapa primeiro, entender o que foi feito e onde tem dívida, depois ler as análises sabendo em que chão elas estão apoiadas.
>
> **Leitura pra sessão futura (humano ou LLM)**: a seção 11 tem roteiro explícito — onde olhar primeiro e como decidir se finaliza a categorização antes de re-analisar.

---

## 1. O mapa pós-hoc da categorização

A categorização não foi linear. Deu várias voltas entre 1/abr e 10/abr (ver `02-categorizacao-storyline.md`). Aqui está organizada em ordem lógica retrospectiva, não cronológica da execução.

### Etapa 0 — Base inquestionável (plataforma × projeto nativo)

**O que seria**: Sankey simples.
- Esquerda: 12 fontes
- Direita: projetos nativos do export (Claude.ai 82, ChatGPT 48, Qwen 0, outras sem conceito de projeto) + categoria "Sem projeto nativo" pros restantes

**Por que importa**: só usa o que o export traz. Sem inferência humana. É o **chão inquestionável** — qualquer análise acima dele precisa declarar o quanto depende da camada interpretada.

**Onde vive**: **não existe** como notebook dedicado. Está implícito em múltiplos lugares (nb 04, nb 05, nb 15) mas nunca foi isolado como representação base independente.

**Dívida**: criar esse notebook seria o primeiro passo de qualquer revisão futura. Candidato: `notebooks/analysis/main-04/00-base-plataforma-projeto.qmd`.

### Etapa 1 — Project_group rodada 1 (1/abr tarde)

**O que fez**: agrupamento manual cross-plataforma, 34 PGs ditados de memória em 3h30min. Resolveu "cada conversa pertence a qual projeto agregador?".

**Onde vive**: `notebooks/enrichment/04-project-enrichment.qmd`.

**Parquet produzido**: `data/curated/enriched_projects.parquet` — 2.011 rows, 39 PGs (cresceu de 34 pra 39 ao longo das revisões posteriores).

**Dívidas**:
- Multi-membership como **string com vírgula** (ex: `"DataLab GAS, Estapar, Eduzz NPS"`) — nunca virou tabela N:M. Filtros têm que usar `str.contains`.
- **Baldes permanentes** (Studies, Portfolio, Personal) agregam coisas heterogêneas. Ficaram porque momentum venceu pureza (ver `03-metodologia-storyline.md` bloco 4.9).
- Cobertura: só 2.011 das 3.268 convs human_ai — 1.257 órfãs sem PG nativo.

### Etapa 2 — Rodada 2: topics + secondary + topic_type (2-5/abr)

**O que fez**: dissecação chat-a-chat de cada PG. Cada conversa ganhou 1 topic primary + 0-1 secondary, e cada topic foi classificado num `topic_type`.

**Onde vive**:
- `notebooks/enrichment/05-project-enrichment-v2.qmd` — notebook principal da dissecação
- `notebooks/enrichment/06-topic-review.qmd` — normalização do vocabulário, merge de duplicatas

**Parquets produzidos**:
- `topics_vocabulary.parquet` — 152 topics controlados, cada um com `topic_type`
- `conversation_topics.parquet` — 3.535 rows (2.010 primary + 1.525 secondary)

**Dívidas**:
- **129 topics primary únicos** com possíveis equivalências não resolvidas (nem todos os 152 do vocabulário aparecem como primary)
- `topic_type` **mistura dimensões**: `project` (ciclo de vida), `learning` (natureza), `grunt-work` (intensidade), `research-analysis-discussions` (atividade). Não é taxonomia homogênea (ver análise crítica 14/abr).
- **Bulk do dia 4 não foi revisado** — você mesmo disse: *"puta trabalho de preguiçoso que vc fez"* (4/abr 12h14). Ficou como está.
- Topics primary são **quase-exclusivos por chat**: cada conv tem 1 primary + 0-1 secondary. Isso tem consequência forte pras análises R-mode (ver achado na seção 5.3).

### Etapa 3 — V3 (5/abr tarde) — descartado

**O que propôs**: hierarquia simétrica Area → Domain → Codes (todo PG encaixaria no mesmo molde).

**Onde vive**:
- `notebooks/enrichment/07-ontology-brainstorm.qmd`
- `notebooks/enrichment/08-domain-consolidation.qmd`

**Status**: nunca virou implementação. Diagnóstico rápido mostrou que projetos e temas não compartilham forma — forçar simetria gerava carga cognitiva exponencial.

**Dívida**: zero. Foi decisão explícita descartar. Registro está em `docs/research/metodologia-categorizacao-granularidade-assimetrica.md` (seção "Ponto de partida — o impasse do V3").

### Etapa 4 — Sankey workspace (6-7/abr)

**O que fez**: iteração de visualização. 4 variantes do Sankey testadas pra encontrar leitura correta.

**Onde vive**:
- `notebooks/enrichment/09-sankey-workspace.qmd`
- `notebooks/enrichment/10-sankey-from-scratch.qmd`
- `notebooks/enrichment/11-sankey-echarts.qmd`
- `notebooks/enrichment/12-duas-setas.qmd`

**Resultado**: Sankey não é saída, é método (ver `03-metodologia-storyline.md` bloco 4.6). A inversão visual (PG → sub_sub → sub → entity) alinhou granularidade conceitual com leitura.

**Dívidas**:
- Muitas variantes — nunca foi decidido qual é canônica
- Arquivos auxiliares `_sankey_echarts_*.html` espalhados na pasta (estado intermediário)

### Etapa 5 — Granularidade assimétrica (7-10/abr)

**O que fez**: hierarquia `PG → entity → sub → sub_sub` com modos assimétricos (atômico / atômico+fases / balde) e 8 overrides. Cobertura: 3.268/3.268 conversas human_ai.

**Onde vive**:
- `notebooks/enrichment/13-entidades-assimetricas.qmd` — entidades com granularidade assimétrica
- `notebooks/enrichment/14-categorizacao-com-orfas.qmd` — incorporação das 1.257 órfãs via "PG Virtual"
- `notebooks/enrichment/15-estrategia-orfas.qmd` — dissecação final das órfãs, 5 dias de trabalho

**Parquet produzido**: `entity_hierarchy.parquet` — 3.292 rows, 16 entities, 123 subs, 187 sub_subs.

**Status**: **NÃO FINALIZADA CONCEITUALMENTE**.

**Dívidas**:
- **`sub_sub` virou rótulo primary de fato** mas schema mantém `entity` como coluna primária. Descompasso nominal vs. funcional deliberado, registrado em `metodologia-categorizacao-granularidade-assimetrica.md` seção "A inversão pragmática" — mas não corrigido.
- **Fadiga como variável registrada nos dias 4-5**: sub_subs criados no fim da dissecação são mais genéricos que os do início. Você mesmo declarou: *"Uma futura re-categorização com tempo ilimitado provavelmente subdividiria alguns desses sub_subs finais"*.
- **Multi-membership continua como string com vírgula** — herdou da Etapa 1.
- **Auditoria de consistência** foi adicionada após bug silencioso (37 convs em "Empty"), mas **outros bugs silenciosos podem existir**.
- **GT Lixo** (182 convs): categoria terminal deliberada, mas 5 convs foram recuperadas do lixo depois. Sinal de que a separação lixo/aproveitável é porosa.

---

## 2. Panorama descritivo do dataset (chão firme)

Isso não depende de nenhuma das etapas interpretadas acima. É o que o pipeline entregou após parse + merge + fixes (ver `01-padronizacao-storyline.md`).

- **3.699 conversas human_ai** em 12 fontes, dez/2022 → mai/2026 (~3.4 anos)
- **ChatGPT**: 32% das conversas, ~3.4 anos (pioneira)
- **Claude Code**: 28% das conversas mas **44% das mensagens human_ai** (e ~93% se incluir subagents) — a ferramenta com a maior densidade de troca por sessao
- **3 CLI tools entraram juntas em Fev/2026** — mudança comportamental concentrada num mês
- **Grok e Kimi entraram em mai/2026** — exploracao recente, ainda com poucas convs (15 no total)
- **Volume cresce acelerado**: 2023 (406), 2024 (481), 2025 (1.259), **2026 (1.520 em 4,3 meses)**

Qualquer análise que trate **mensagem** como unidade vira análise de Claude Code. As análises a seguir usam **conversa** como unidade pra manter equilíbrio.

---

## 3. O que as 5 análises do 04 fazem — e em que chão estão apoiadas

Produzidas em 14/abr/2026 aplicando o framework analítico (`docs/research/framework-analitico.md` — Cattell × técnicas × espelho/janela).

**Chão que usam**:

| Análise | Depende de | Gradiente de dependência |
|---|---|---|
| P-mode (evolução temporal) | Etapa 2 (topic, topic_type) | ALTA — se Etapa 2 mudar, achados podem mudar |
| Q-mode (cluster de plataformas) | Etapa 2 (topic_type) + `source` | MÉDIA — perfil `source` é firme, `topic_type` é interpretado |
| R-mode (estrutura semântica) | Etapa 2 (topic) + `source` | ALTA — topic é central; reformulação pela via `source` mitiga |
| Sequential R-mode | Etapa 1 (PG) | MÉDIA — PG é mais estável que topic/entity |
| Platform Signatures | Etapa 2 (topic_type) + `source` + `message_count` | BAIXA-MÉDIA — `message_count` é chão firme |

**Implicação honesta**: as análises P-mode e R-mode são as mais expostas a revisão futura. Q-mode e Signatures são mais estáveis.

Nenhuma delas usa a Etapa 5 (entity_hierarchy) diretamente. Se usassem, a dependência seria crítica.

### 3.1 P-mode — evolução temporal dos topics

`notebooks/analysis/main-04/01-pmode-evolution.html`

**Pergunta**: como os topics migraram ao longo de 4 anos?

**Achados** (sujeitos a revisão se Etapa 2 mudar):
- Composição por `topic_type` muda: 2023 (`learning` forte), 2025 (sub-project + exploration emergem), 2026 (`project` explode)
- MDS dos 4 anos mostra que **não é linear** — 2023/2024 próximos, 2025 começa a deslocar, 2026 distante (ruptura)
- Volume de 2026 em 3,5 meses supera os anos anteriores

**Posição epistêmica**: **espelho produtivo** — a evolução revelada é do observador. É achado autoetnográfico.

### 3.2 Q-mode — cluster de plataformas

`notebooks/analysis/main-04/02-qmode-platforms.html`

**Pergunta**: quais plataformas têm perfil de uso parecido?

**Achados** (chão parcialmente firme):
- **CLIs formam cluster baixo**: claude_code, codex, gemini_cli — ~90-97% `project`
- **Web-chats diversificados**: ChatGPT tem 48% project + 21% learning + 7.7% theme; Claude.ai tem 69% project + 14% deep-dive
- **NotebookLM outlier** (web-rag, volume de chat baixo)

**Posição epistêmica**: **janela** — affordances são fato externo. Decisão humana (onde usar cada ferramenta) é filtro, mas resultado reflete ferramentas.

### 3.3 R-mode — estrutura semântica dos topics

`notebooks/analysis/main-04/03-rmode-topics.html`

**Achado nulo reformulador** — sanity check no dado bruto antes da análise:

| Par | Coocorrência em conv |
|---|---|
| Pre-GT Mixed Analysis × GT Mixed Analysis | 62 (total) |
| GT Mixed × Qualia Core | **0** |
| GT Mixed × Obsidian Qualia Coding | 1 |
| Qualia Core × Obsidian Qualia Coding | **0** |

**Isso não é achado metodológico estável — é consequência da Etapa 2**: topics primary+secondary são quase-exclusivos por chat. Relação conceitual não implica multi-membership formal.

**Se a Etapa 2 for revisada** (ex: permitir 3-4 topics por conv, como codificação qualitativa múltipla clássica), o padrão pode mudar.

A análise reformulada usa **similaridade de perfil cross-plataforma** — topics clusterizam por onde são usados (Claude Code × ChatGPT × Claude.ai), não por relação conceitual.

**Posição epistêmica**: ambígua. Topics são espelho; distribuição cross-plataforma é janela parcial.

### 3.4 Sequential R-mode — genealogia temporal

`notebooks/analysis/main-04/04-sequential-rmode.html`

**Chão**: Etapa 1 (PG) + sequência cronológica. Mais estável que P-mode/R-mode.

**Achados**:
- **Triângulo Obsidian confirmado**: Qualia Coding ↔ Mirror Plugin ↔ Qualia Core com >21 transições bidirecionais cada par
- **TQSA ↔ Onboarding Smiles** (11+10) — sucessão documentada
- **GT Mixed Analysis é hub**: 117 convs mas transições dispersas — projeto teórico que puxa de muitos lugares

**Posição epistêmica**: mais **janela** — sequência temporal é fato do dado.

### 3.5 Platform Signatures — perfis + profundidade

`notebooks/analysis/main-04/05-platform-signatures.html`

**Chão**: `source` + `message_count` + `topic_type`. Os dois primeiros são firmes.

**Achados**:
- Resíduos chi² padronizados revelam signatures distintas (CLIs puxam project; ChatGPT puxa learning+theme; Claude.ai puxa deep-dive)
- **Claude Code é outlier de profundidade**: 1-2 ordens de grandeza acima das outras em mediana de `message_count`
- Obsidian Qualia Coding no extremo direito da faixa Claude Code (projeto-denso do dataset)

**Posição epistêmica**: mista. Perfil de uso é janela; topic_type é espelho.

---

## 4. Síntese — o que o 04 responde às perguntas-guia

### Pergunta A (fenômeno, `fundamentacao-teorica.md` seção 5.2)

Trajetória opera em **3 camadas simultâneas**, cada uma visível em uma análise diferente:

1. **Temática** — o que investigo muda (P-mode)
2. **Ferramental** — cada plataforma ocupa nicho (Q-mode, Signatures)
3. **Genealógica** — projetos alternam em sequência (Sequential)

Co-produção humano-AI é visível nas 3 camadas juntas.

### Pergunta B (método)

Respondida pelo **processo de produzir o 04**:
- Autoethnography: dataset é trajetória
- Autobiographical design: Qualia Coding aparece com 396 convs (maior topic)
- Autotechnography: a Hipótese 1 falhou e foi reformulada em co-ativação — sem IA não teria havido reformulação; sem humano não teria havido reconhecimento
- Meta-autoetnografia: este storyline analisa o dataset que o contém

Contribuição metodológica: autoetnografia de interação humano-AI pode ser quantitizada sem perder caráter qualitativo, desde que taxonomia seja êmica, análises declarem posição espelho/janela, violações sejam lidas como informação, e processo seja registrado como dado.

---

## 5. Dívidas consolidadas — checklist pra próxima sessão

Organizado por etapa, com prioridade.

### Etapa 0 (base) — prioridade alta

- [ ] **Criar `notebooks/analysis/main-04/00-base-plataforma-projeto.qmd`** — Sankey plataforma ↔ projeto nativo isolado (sem inferência, só export). Chão inquestionável que serve de baseline pra todas as análises acima.

### Etapa 1 (PG) — prioridade média

- [ ] Decidir se **multi-membership** vira tabela N:M de verdade ou continua como string com vírgula
- [ ] Decidir status dos **baldes permanentes** (Studies, Portfolio, Personal) — documentar ou consolidar

### Etapa 2 (topics) — prioridade alta (afeta análises)

- [ ] Revisar **bulk do dia 4** do nb 15 que não foi revisado (você mesmo marcou como dívida em 4/abr 12h14)
- [ ] Consolidar **129 topics primary** — identificar e mergear equivalências
- [ ] Revisar `topic_type` — 16 tipos misturam dimensões (atividade × natureza × ciclo de vida × intensidade). Decidir se divide em múltiplas colunas ou aceita como está com doc explícito

### Etapa 4 (Sankey) — prioridade baixa

- [ ] Decidir qual das 4 variantes é a canônica, arquivar o resto
- [ ] Limpar arquivos auxiliares `_sankey_echarts_*.html`

### Etapa 5 (entity hierarchy) — prioridade alta (não fechou)

- [ ] Decidir se **renomeia `entity` → `macro_container`** (dado que sub_sub é o rótulo real operacionalmente), ou mantém nomenclatura original com doc explícito
- [ ] Re-categorizar **sub_subs genéricos dos dias 4-5** da dissecação (produto da fadiga)
- [ ] Adicionar **mais validações automáticas** além da auditoria de topic_promote — cobrir outros cenários de bug silencioso
- [ ] Revisar **GT Lixo** — porque 5 foram recuperadas? Sinal de que mais podem ser recuperáveis

### Análises empíricas — prioridade média

- [ ] **Re-rodar P-mode e R-mode** após finalização da Etapa 2 (mais expostas à revisão)
- [ ] Q-mode, Sequential, Signatures podem ficar como estão — dependência mais baixa
- [ ] Considerar **inter-rater em amostra** se objetivo for publicação (análise crítica 14/abr)

### Meta

- [ ] **Decidir público do projeto** (portfólio / metodológico publicável / doutorado / outro) — afeta quais dívidas são críticas

---

## 6. Roteiro pra sessão futura (humano ou LLM)

Se você entra no projeto agora e quer **revisar a categorização**:

1. Leia esta seção 1 inteira (mapa das 6 etapas) — sabe o que existe e onde
2. Leia `docs/research/metodologia-categorizacao-granularidade-assimetrica.md` — método completo, retrospectiva 10/abr
3. Abra `notebooks/enrichment/15-estrategia-orfas.qmd` — estado final atual da Etapa 5
4. Verifique `data/curated/` — os 4 parquets são o output real
5. Decida entre duas rotas:
   - **Rota A — finalizar primeiro, analisar depois**: ataca dívidas da seção 5 em ordem de prioridade, depois re-roda análises do 04
   - **Rota B — analisar primeiro, finalizar depois**: segue usando Etapa 5 como chão, aprofunda análises existentes, finaliza categorização só quando travar

Se você entra no projeto e quer **aprofundar análises**:

1. Leia seção 3 acima (o que cada análise faz)
2. Veja a tabela de dependências — escolha análises com chão mais firme (Q-mode, Sequential, Signatures)
3. Para análises mais expostas (P-mode, R-mode), trate achados como provisórios

Se você entra e quer **contribuir metodologicamente**:

1. Leia `03-metodologia-storyline.md` inteiro — metodologia consolidada
2. Leia `docs/research/framework-analitico.md` — framework Cattell × técnicas aplicado
3. Veja `docs/research/serie-canonica-como-dado.md` — status dos storylines como dado
4. As 5 análises do 04 são casos concretos do framework — podem ser expandidas ou criticadas

---

## 7. Posição epistêmica global

Consolidando o que cada análise opera:

| Análise | Gradiente | Razão |
|---|---|---|
| P-mode | **Espelho produtivo** | Topics são categorização humana; evolução revela observador |
| Q-mode | **Janela** | Affordances das plataformas são externas |
| R-mode | **Ambíguo** | Topics são espelho; distribuição cross-plataforma é janela |
| Sequential | **Mais janela** | Sequência temporal é fato do dado |
| Signatures | **Misto** | topic_type espelho; profundidade janela |

Conforme `framework-analitico.md` seção 5 previa: espelho não é bug quando o objeto é a própria trajetória mediada. É feature.

---

## 8. O que este storyline é e o que não é

**É**:
- Mapa pós-hoc da categorização em 6 etapas, com dívidas
- Síntese das 5 análises empíricas com gradiente de dependência declarado
- Roteiro de revisão pra sessões futuras

**Não é**:
- Fim do trabalho de categorização (Etapa 5 não fechou)
- Análise completa do dataset (5 análises são prova de conceito; o dataset suporta dezenas mais)
- Decisão final sobre público do projeto (continua em aberto — ver análise crítica 14/abr)

Este documento foi produzido em 14/abr/2026 e reflete o estado de então. Qualquer revisão futura da categorização deve atualizar esta seção 1 antes de qualquer nova análise.
