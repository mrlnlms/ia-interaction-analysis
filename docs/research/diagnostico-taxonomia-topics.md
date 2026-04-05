# Diagnostico da Taxonomia de Topics

Data: 05/abr/2026
Contexto: apos rodada 2 completa (152 topics, 16 topic_types, 39 groups dissecados)

## 1. A linhagem dos dados

O dataset passou por refinamentos progressivos, cada um tentando extrair mais sentido semantico dos dados brutos:

```
Plataforma (project nativo)     — onde o chat vivia na interface
  → project_group (rodada 1)    — agrupamento cross-plataforma, 39 groups
    → group_type (etapa 1 R2)   — natureza macro do group
      → topic (etapa 2 R2)      — o que de fato a conversa tratava
        → topic_type            — tentativa de classificar a natureza do topic
        → topic_secondary       — dimensao transversal opcional
```

Cada camada reduziu ruido e aumentou precisao semantica. Mas cada camada tambem herdou decisoes e limitacoes da anterior — e, como veremos, **o mesmo problema de classificacao se repetiu em dois niveis** (group_type e topic_type), com a mesma causa raiz.

## 2. A premissa correta

Os projects nativos das plataformas (ChatGPT folders, Claude.ai projects) representam a **realidade organizacional do momento** — onde o usuario alocou a conversa. Mas isso nao significa que semanticamente aquilo estava organizado corretamente. Um chat sobre estatistica bayesiana pode morar dentro do projeto "Personal" simplesmente porque foi ali que o usuario o colocou.

Portanto: apos a rodada 1, os nomes dos projects e project_groups tem **peso de confianca baixo como descritores semanticos**. Servem como base inicial, nao como verdade.

## 3. O que cada camada tentou e conseguiu

### project_group (rodada 1)

**Intencao:** agrupar projects de plataformas diferentes que se referiam ao mesmo trabalho.
**Resultado:** 39 groups, 2.011 conversas mapeadas. Funciona bem como container estavel.
**Limitacao:** agrupou mais do que desmembrou. Groups heterogeneos como "Studies" (108 convs), "Portfolio" (112 convs), "Personal" (43 convs) viraram sacolas onde coisas muito diferentes coabitam. O project_group nomeou o **container**, nao o **conteudo**.

### group_type (etapa 1, rodada 2)

**Intencao:** classificar a natureza de cada project_group — distinguir "isso e um projeto com escopo" de "isso e uma sacola tematica" de "isso e um contexto organizacional".

**Resultado:** 13 tipos para 34 groups:

| group_type | groups | o que tentava dizer |
|---|---|---|
| projeto (10) | Obsidian Qualia Coding, Caju, Indrive Try, Estapar... | trabalho concreto com escopo e entregas |
| macro-projeto (2) | Sicredi, DataLab GAS | projeto grande com sub-entregas |
| org-projeto (1) | Dasa | a empresa, nao o projeto — o container organizacional |
| smiles-projeto (4) | TQSA, Club Smiles, Observatorio, DeepVoC | projetos dentro do contexto Smiles |
| micro-projeto (2) | obsidian-e2e-visual-test-kit, Youtube_Gemini Skill | projetos minusculos |
| projeto-academico (1) | TCC Mercado Pet | projeto vinculado a instituicao |
| project (1) | Whatsapp Interaction | typo (ingles vs portugues) |
| tema (3) | GT Mixed Analysis, Estatistica e Teoria, Heatmap | interesses intelectuais recorrentes |
| atividade (2) | Onboarding Smiles, Onboarding More | processos com timeline mas sem "produto" |
| exploracao (2) | CLI Exploration, Obsidian Vault Exploration | terreno sendo explorado |
| studies-research-topics (2) | Studies, Academics | contextos amplos de estudo |
| portfolio (1) | Portfolio | contexto de organizacao pessoal |
| personal (1) | Personal | vida pessoal |
| work-and-jobs (1) | Work and Jobs | vida profissional |

**O que funcionou:** a intuicao por tras. O pesquisador percebeu que Dasa nao e um projeto — e o **lugar** onde projetos acontecem (Nav Pro, Painel Medico, Labels). Que Studies nao e um tema — e o **espaco** onde temas diferentes coabitam. Que GT Mixed Analysis comecou como tema mas virou projeto com escopo real (a analise, as entregas). Essas distincoes sao reais.

**O que nao funcionou:** 7 variantes de "e um projeto" (projeto, macro-projeto, org-projeto, smiles-projeto, micro-projeto, projeto-academico, project) tentando capturar escala, vinculo institucional e contexto organizacional ao mesmo tempo. O mesmo problema que reaparecera no topic_type — dimensoes diferentes comprimidas num unico rotulo.

### topic (etapa 2, rodada 2)

**Intencao:** identificar, conversa a conversa, o que de fato estava sendo tratado. Ir alem do project_group (que nomeia o container) e dizer o conteudo semantico real.

**Resultado:** 152 topics, atribuidos em 5 sessoes (02-05/abr/2026). Granularidade real — de "Obsidian Qualia Coding" (396 convs) a "Bayesian Inference" (2 convs).

**Limitacao:** processo caotico, baseado na memoria do pesquisador sobre conversas de ate 3 anos atras. Alguns topics sao solidos (projetos concretos com entregas claras), outros sao provisorios (aprendizados vagamente lembrados). Mas como primeira passada de codificacao qualitativa, e um resultado valido — forcou a passagem por cada conversa e gerou material pra revisao.

### topic_type (durante etapa 2, rodada 2)

**Intencao:** classificar a natureza de cada topic — o mesmo que o group_type tentou um nivel acima.
**Resultado:** 16 tipos criados ao longo do processo, de forma ad hoc.
**Limitacao:** **este e o nucleo do problema.** Os 16 tipos repetem e amplificam o erro do group_type: misturam dimensoes que nao estao no mesmo eixo. Detalhado na secao 4.

### topic_secondary (durante etapa 2, rodada 2)

**Intencao:** capturar uma dimensao transversal que se perderia se so houvesse o topic. Ex: conversa sobre "Goomer - Pesquisa de Precos" (topic) que fundamentalmente envolve amostragem (secondary).
**Resultado:** 1.525 atribuicoes secondary. 23 topics existem apenas como secondary (nunca como primary).
**Limitacao:** limitado a 1 valor por conversa, 1 nivel. Mas a intuicao era correta: existem dimensoes ortogonais ao topic que precisam ser preservadas.

## 4. O problema central: dimensoes colapsadas

O mesmo problema aparece em **dois niveis da hierarquia**:

- **group_type** (13 tipos para 34 groups) mistura escala, vinculo e contexto
- **topic_type** (16 tipos para 152 topics) mistura escala, atividade, intensidade, contexto e dominio

A causa raiz e a mesma: uma unica coluna de classificacao tentando responder multiplas perguntas sobre a mesma coisa.

### As 6 dimensoes dentro do topic_type

| Dimensao | O que responde | topic_types que tentam capturar |
|---|---|---|
| **Escala do esforco** | Qual o tamanho? | project, sub-project, micro-project |
| **Atividade** | O que eu fazia? | grunt-work (dev, documentation, trash), survey-critique, research-analysis-discussions |
| **Intensidade** | Quanto me dediquei? | learning, deep-dive, exploration, exploring-ideas |
| **Contexto de vida** | Em que esfera? | personal, career, theme, study |
| **Estagio** | Qual a maturidade? | exploring-ideas (embriao) vs project (consolidado) |
| **Dominio tematico** | Que area? | pkm, research-analysis-methods (invadem o territorio do topic) |

### Evidencias do problema

1. **O padrao se repete nos dois niveis.** group_type tem 7 variantes de "projeto"; topic_type tem 3 (project, sub-project, micro-project).
2. **learning vs deep-dive:** mesma natureza, diferem so em intensidade. PKM (50 convs, learning) e tao aprofundado quanto MCA (26 convs, deep-dive).
3. **exploration vs exploring-ideas:** 4 vs 12 topics, nomes quase identicos, conteudos misturados.
4. **project / sub-project / micro-project:** tres rotulos pra mesma coisa em escalas diferentes. A escala e capturavel pela hierarquia.
5. **secondary-only topics como atividades:** dev (416), UX Research (239), documentation (64) nunca sao primary. Sao dimensoes transversais.
6. **Types de 1-2 membros invadindo o dominio do topic:** pkm, research-analysis-methods. Sao subcategorias tematicas disfarçadas de type.
7. **GT Mixed Analysis como "tema":** classificado assim no group_type, mas e tanto tema quanto projeto. Coisas evoluem — a taxonomia precisa acomodar isso.

## 5. Solucao proposta: modelo Area → Domain → Codes

### 5.1 Visao geral

O modelo separa tres niveis com responsabilidades distintas:

```
Area (topo)              — esfera da vida (Work, Learning, Personal, Projects)
  └── Domain             — sobre o que (Sicredi, Statistics, Job Search)
       └── Codes (finos) — com o que especificamente, por conversa (benchmark, MCA, cv-writing)
            └── Code amplo — o que se faz — derivado do codebook (dev, exploring, reading)
```

- **Area** responde "em que esfera da minha vida?"
- **Domain** responde "sobre o que?" (o que era "topic" na rodada 2, agora renomeado)
- **Codes finos** respondem "com o que especificamente?" (1..N por conversa)
- **Codes amplos** respondem "o que se faz?" — derivados automaticamente do codebook, nunca atribuidos manualmente

### 5.2 Natureza do domain

Cada domain tem uma **natureza** que diz o que ele e:

| natureza | o que e | exemplos |
|---|---|---|
| **projeto** | tem escopo, entregas, timeline | Sicredi, Caju, Obsidian Qualia Coding, SENAC Teaching |
| **assunto** | tema intelectual explorado | Statistics, Filosofia, PKM |
| **area** | esfera de vida continua, sem fim | Financial |
| **atividade** | algo que se faz (sem exigir recorrencia) | Job Search, Livros e Resumos |

Esses 4 valores substituem os 16 topic_types e os 13 group_types. A escala (macro/sub) e capturada pela hierarquia (parent/child). A intensidade e derivavel dos dados quantitativos. O estagio e derivavel da hierarquia temporal.

### 5.3 Codebook hierarquico

Os codes se organizam num codebook onde codes finos tem parents amplos:

```
Codebook (exemplos):

dev                          UX-research                 exploring
  ├── codemirror               ├── benchmark               ├── concept-comparison
  ├── StateField               ├── desk-research            └── ideation
  ├── GAS                      ├── heuristics-evaluation
  └── markdown-parsing         └── journey-mapping        reading
                                                            ├── literature-review
design                       data-analysis                  └── book-summary
  ├── CSS                      ├── MCA                        ├── working-backwards
  ├── dark-mode                ├── correspondence-analysis    └── bartleby
  ├── UI-layout                └── regression
  └── settings-tab                                         studying
                             documentation                   ├── bayesian
career-development             ├── process-doc               ├── prior
  ├── cv-writing                └── integration-flow          └── posterior
  └── linkedin-optimization
```

**Principio:** o code amplo diz **o que se faz** (dev, design, reading, exploring). Os codes finos dizem **com o que** (codemirror, Harman, MCA). O domain ja diz **sobre o que** (Obsidian Qualia Coding, Filosofia). Sem redundancia entre os niveis.

**Em Work/Projects**, os codes amplos sao atividades de trabalho: dev, design, UX-research, documentation, data-analysis.
**Em Learning**, os codes amplos sao modos de engajamento: reading, exploring, studying, book-summary, researching.
A logica e a mesma em qualquer area.

O codebook e aberto — cresce com os dados, e os agrupamentos emergem do uso. Codes finos sao atribuidos por conversa; codes amplos sao derivados automaticamente pela hierarquia do codebook.

### 5.4 Dimensoes descartadas como coluna (derivaveis)

| Dimensao | Por que nao precisa de coluna | Como e derivada |
|---|---|---|
| Intensidade de engajamento | Ja esta nos dados quantitativos | Volume de conversas, msgs, recorrencia temporal |
| Estagio da ideia | Ja esta na hierarquia temporal | Blog Ideas com 9 convs curtas vs Obsidian Qualia com 400 |
| Escala do esforco | Ja esta na hierarquia de domains | Position na arvore (parent/child) indica escala |
| Contexto de vida | Ja esta na hierarquia | Subir ate a area raiz = contexto |

### 5.5 Qualidade como flag separada

`trash` e `duplicada` nao sao natureza nem code — sao flags de qualidade. Vivem numa tabela separada (`conversation_quality`) pra filtrar na analise sem poluir a taxonomia.

### 5.6 Schema dos parquets

```
domain_hierarchy
  - domain (PK)
  - parent (FK → domain, null = area topo)
  - natureza (projeto | assunto | area | atividade)
  - area_topo (calculado — raiz da arvore)

codebook
  - code (PK)
  - parent_code (FK → code, null = code amplo raiz)

conversation_domains
  - conversation_id (FK)
  - domain (FK)

conversation_codes
  - conversation_id (FK)
  - code (FK, code fino, 1..N por conversa)

conversation_quality
  - conversation_id (FK)
  - flag (trash | duplicada)
```

### 5.7 O que o modelo permite

**Cruzamento cross-domain pelos codes:** `MCA` aparece em Learning (estudando) e em Work/Sicredi (aplicando). `dev` aparece em Projects e em Work/Dasa. Os codes sao a ponte entre areas — permitem ver que conhecimento adquirido em Learning foi aplicado em Work.

**Modos de Cattell:** o dataset com domains + codes + tempo + plataforma permite todos os 6 modos:
- **R-mode:** como codes coocorrem (quais atividades se combinam)
- **Q-mode:** como plataformas se diferenciam por perfil de codes amplos
- **P-mode:** como o espaco de codes muda ao longo de 3 anos
- **O-mode:** trajetoria de cada plataforma no tempo
- **T-mode:** ciclos sazonais (meses × codes amplos)
- **S-mode:** snapshot atual — o que diferencia plataformas agora

**Gancho para orfaos:** com a estrutura de domains + codebook definida, as ~1.254 conversas orfas podem ser classificadas: atribuir domain (se encaixar no que existe) + codes finos (olhando o conteudo). Nao forcar — o que nao encaixa fica de fora ou revela domain/code novo.

## 6. Proximos passos

### 6.1 Consolidar o modelo (imediato)

1. **Revisar os 152 topics atuais** e reclassificar como domains com natureza (projeto/assunto/area/atividade). Alguns topics atuais vao virar codes (ex: `dev`, `documentation`, `UX Research` — hoje sao topics secondary-only, no modelo novo sao codes). Outros vao virar domains com parent (ex: `Profile Backup` → parent = AI Interaction Analysis).
2. **Definir as areas topo.** Candidatas: Work, Learning, Personal, Projects. Validar se cobrem tudo.
3. **Montar a hierarquia de domains** (parent/child). Boa parte ja existe implicitamente nos dados.
4. **Iniciar o codebook** — comecando com os codes amplos mais evidentes (dev, design, UX-research, reading, exploring, studying, documentation, data-analysis) e populando os codes finos a partir dos dados existentes.

### 6.2 Passada de codificacao (rodada 3)

5. **Codificar conversas com codes finos.** Essa e a passada real — conversa a conversa, atribuindo 1..N codes por conversa. Pode ser feita incrementalmente por domain.
6. **Usar os domains ja mapeados como gancho** pra classificar as ~1.254 conversas orfas. O que encaixar, entra. O que nao encaixar, pode revelar domain ou code novo.

### 6.3 Validacao e analise

7. **Validar o codebook** — apos a passada, revisar se os agrupamentos de codes amplos fazem sentido. Ajustar hierarquia do codebook conforme necessario.
8. **Exportar parquets finais** — domain_hierarchy, codebook, conversation_domains, conversation_codes, conversation_quality.
9. **Iniciar analises** com os modos de Cattell, usando os codes como unidade cruzavel.

### 6.4 Artefatos

- Notebook de brainstorm: `notebooks/enrichment/07-ontology-brainstorm.qmd` (V1 → V2 → V3, com diagramas e exemplos)
- Este diagnostico: `docs/research/diagnostico-taxonomia-topics.md`
- Parquets da rodada 2 (input): `data/curated/topics_vocabulary.parquet`, `conversation_topics.parquet`, `enriched_projects.parquet`

## 7. Nota sobre o processo

A dificuldade deste trabalho de categorizacao nao e tecnica — e epistemica. O pesquisador esta classificando suas proprias conversas de ate 3 anos atras, baseado em memoria e no que os dados brutos mostram (titulos, primeiras mensagens, metadados de plataforma). Algumas classificacoes sao certas (projetos concretos com entregas claras), outras sao aproximacoes (temas vagamente lembrados), outras sao erros que so aparecem quando voce olha o dado de perto.

O processo iterativo — classificar, ver a tabela, corrigir, ver de novo — nao e ineficiencia. E o metodo. Em codificacao qualitativa (Grounded Theory, analise tematica), o primeiro ciclo de open coding sempre e revisado num segundo ciclo (axial/focused coding). Ninguem usa o primeiro ciclo direto. A clareza e produto da iteracao, nao premissa dela.

O notebook 05 cumpriu essa funcao: forcou a passagem por cada conversa e gerou o material pra revisao. Os parquets que ele produziu sao um **snapshot de um ciclo analitico** — servem como input pro proximo ciclo, nao como verdade final. O modelo V3 (Area → Domain → Codes) e o framework que guia o proximo ciclo.
