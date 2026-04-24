# Perfil Técnico-Metodológico do Projeto

**Observatório VOC + DeepVoC** — Ecossistema de auditoria, analytics e NLP para programas de pesquisa Voice of Customer  
Plataforma: Qualtrics | Empresa: GOL Smiles  
Autor: Marlon Lemes (Senior UX Researcher & Data Analyst)  
Estado: 16/abr/2026

---

## 1. Engenharia de Dados

### 1.1 Arquitetura geral — dois projetos integrados

O ecossistema é composto por dois projetos complementares que se comunicam via bridge module:

```
observatorio-voc/                          DeepVoC/
├── qualtrics/pipeline/                    ├── src/pipeline.py (CLI automatizado)
│   ├── readers.py                         ├── src/config.py
│   ├── consolidate.py (JOIN dist+resp)    ├── src/yaml_config.py
│   ├── enrich.py (ondas, cohort)          ├── src/embeddings.py
│   ├── flags.py (bounces, speeders)       ├── src/nlp_filters.py
│   └── run.py (orquestrador)             └── src/plotly_config.py
│
├── src/deepvoc_bridge.py ←────────────────── lê outputs do DeepVoC
├── src/survey_results.py (SurveyAnalyzer)
├── src/outros_analysis.py (NMF)
│
├── projects/{COB,Club,SHOP,VoeBiz,...}/   ├── projects/{club,cob,churn,...}/
│   ├── input/ (distribution.csv,          │   ├── input/ (.parquet)
│   │          responses.csv, meta.yaml)   │   ├── data/{corpus,embeddings,
│   └── report/ (index.qmd,               │   │        pipeline_unificado}/
│                consolidated.parquet)     │   ├── export/ (TXTs para LLM)
│                                          │   ├── analysis/qualitative/
├── templates/ (dashboard, waves, slides)  │   └── report/ (notebooks .qmd)
├── utils/ (export, render, merge)         │
└── setup.yaml (config central)            └── setup.yaml (fonte de verdade)
```

### 1.2 Pipeline Observatório — consolidação de dados Qualtrics

```python
from qualtrics.pipeline import run_pipeline
df, report = run_pipeline(
    dist_path='projects/COB/input/distribution.csv',
    resp_path='projects/COB/input/responses.csv',
    output_path='projects/COB/report/data/consolidated.parquet',
    wave_strategy='monthly',  # ou 'gap' para VoeBiz
)
```

**Etapas:**
1. Lê Distribution History (paradata de envio) + Survey Responses (conteúdo coletado)
2. LEFT JOIN por Response_Id
3. Detecta ondas — `monthly` (mês calendário) ou `gap` (gaps >N dias entre Invites)
4. Vincula Invite → Reminder via Transaction_Id (100% match em COB, Club, SHOP)
5. Atribui Cohort (safra de entrada) e First_Wave
6. Adiciona flags: `Is_Speeder`, `Is_Hard_Bounce`, `Is_Straightliner`
7. Salva Parquet + meta.yaml

### 1.3 Pipeline DeepVoC — descoberta de tópicos com BERTopic

```
01-data-quality → 02b-embedding-minilm → 10-bertopic-pipeline-unificado
                                                  ↓
                            20-perfil-temporal + 21-coocorrência-temas
                                                  ↓
                                        22-síntese-qualitativa
                                                  ↓
                                    [P1 → P2 → P3 → P4 com LLMs]
                                                  ↓
                              23-visualizar + 24-relatório + 25-profiling
                                                  ↓
                                  (opcional) 30-segmentação-acm
                                                  ↓
                                        31-consolidar-dados
```

Cada notebook gera outputs consumidos pelo seguinte. Pipeline reprodutível via CLI: `python -m src.pipeline club --run-only`.

### 1.4 Bridge module — integração bidirecional

`observatorio-voc/src/deepvoc_bridge.py` lê outputs do DeepVoC para enriquecer survey reports:

| Dado lido | Fonte | Uso |
|---|---|---|
| `bertopic_final.csv` | Classificação texto→tema | Distribuição temática por grupo NPS |
| `nomes_meta_temas.json` | Nomes refinados + macro-temas | Labels nos reports |
| `meta_tema_XX_analise.json` | Verbatims curados (P1) | Falas representativas por tema |

Graceful degradation: se DeepVoC não está instalado, `bridge.available = False` e tabs de temas não aparecem — report renderiza normalmente.

Roteamento per-question para projetos derivados (club_q4, club_q7, club_q12) via `QUESTION_PROJECT_MAP`.

### 1.5 Projetos e escala

| Projeto | Registros | Feedbacks NLP | Tipo | Wave Strategy |
|---|---|---|---|---|
| Club Smiles | 2.4M | ~23.000 | NPS fidelidade | monthly |
| COB (Cartão Cobranded) | 587K | ~9.000 | NPS cartão | monthly |
| Churn Club | 107K | ~2.300 | Churn/cancelamento | monthly |
| Shopping | 80K | ~1.300 | NPS shopping | monthly |
| VoeBiz | 152K | ~900 | CSAT/CES corporativo | gap |
| Inativos | 36K | ~130 | Cartões não ativados | monthly |
| COB Inativos | 36K | — | Inativos cartão | monthly |

Projetos derivados per-question (Club): club_q4 (14.791 textos), club_q7 (6.014), club_q12 (2.674).

### 1.6 Configuração centralizada

`setup.yaml` é fonte única de verdade — define por projeto: colunas de texto, coluna NPS, estratégia de onda, labels de perguntas, colunas de "Outros" (`other_text_column`), e metadados.

Column mapping por projeto (`column_mapping.py`) padroniza nomes entre surveys diferentes.

### 1.7 Templates reutilizáveis

| Template | Função |
|---|---|
| `dashboard/body-v6.qmd` | Dashboard NPS executivo |
| `waves-analysis-v12.qmd` | Análise de ondas (7 métricas × cohort × dispositivo) |
| `survey-results.qmd` | Report completo por pergunta (dispatch por tipo) |
| `slides.qmd` | Apresentação RevealJS |

Modularizado via includes: `_cohort_v11.qmd`, `_entregabilidade_v10.qmd`, `_metrica_template_v7.qmd`, `_device_v11.qmd`.

### 1.8 Exportação multi-formato

| Formato | Método |
|---|---|
| HTML standalone | `STATIC_EXPORT=1 quarto render` (~18MB com PNGs via kaleido 1800×900px) |
| PDF | `decktape` sobre RevealJS |
| Markdown + PNG | `--to gfm` |
| MD-lite (LLM-friendly) | `export_reports.py` |

---

## 2. Ciência de Dados

### 2.1 NLP — Topic Modeling com BERTopic

**Stack:** MiniLM 384d (embeddings) → UMAP (redução dimensional) → HDBSCAN (clustering) → c-TF-IDF (representação) → clustering hierárquico (meta-temas)

**Hierarquia de tópicos:** ORIGINAL (~85%) → LINKED (~10%) → NICHO (~5%)

**Parâmetros adaptativos por tamanho do corpus:**

| Corpus | UMAP neighbors | min_cluster | MIN_VOLUME |
|---|---|---|---|
| <500 | 5 | n/30 | max(3, n/25) |
| 500-2000 | 10 | n/100 | 15 |
| 2000-5000 | 15 | min(50, n/10) | 30 |
| ≥5000 | 15 | min(50, n/10) | 50 |

**Threshold de clustering:** `MIN_TOPICS_FOR_CLUSTERING = 8`. Abaixo disso, tópicos são usados diretamente como meta-temas. Modo fallback para datasets muito pequenos com recuperação de outliers por similaridade (threshold 0.3).

**Resultados por projeto:**

| Projeto | Textos | Meta-temas | Modo |
|---|---|---|---|
| Club | 23.479 | 14 | Normal (clustering hierárquico) |
| COB | 9.115 | 9 | Normal |
| Churn | 2.293 | 5 | Normal |
| Shop | 1.298 | 13 | Direto (<8 elegíveis) |
| VoeBiz | 897 | 6 | Direto |
| Inativos | 474 | 3 | Fallback |

### 2.2 NMF Topic Modeling — campos "Outros"

`src/outros_analysis.py` sintetiza respostas de texto livre em campos "Outros" de perguntas fechadas (MC/MCM) via NMF (sklearn):

```python
texts = clean_texts(df["Q5_6_TEXT"])       # ~180 stopwords PT-BR
result = discover_topics(texts, n_topics=6)
```

Integrado automaticamente no `survey-results.qmd` — tab "Outros" aparece se `other_text_column` está configurada no `setup.yaml`.

### 2.3 Análise de sobrevida (Survival Analysis)

Aplicada à permanência em surveys (Kaplan-Meier, Cox PH):

| Análise | Método | Pergunta |
|---|---|---|
| Curvas de sobrevivência | Kaplan-Meier | Quanto tempo até o respondente completar? |
| Fatores de risco | Cox PH (riscos proporcionais) | Quais variáveis aceleram/retardam conclusão? |
| Hazard Ratio | Cox PH | Qual o risco relativo entre grupos? |
| GLM Binomial | statsmodels | Modelagem de taxas (0-1) |

14 análises de sobrevida implementadas no projeto Club (`analise-sobrevida-v2.qmd`).

### 2.4 Power Analysis

Calculadora dedicada em RevealJS (`power/`). Aplicada para dimensionamento amostral de cada pesquisa contínua — determina se a onda corrente tem poder estatístico suficiente para detectar diferenças relevantes.

### 2.5 Segmentação de clientes — ACM + K-Means

**Análise de Correspondência Múltipla (ACM)** via `prince`:
- Preserva natureza categórica dos dados
- K-Means sobre dimensões ACM gera clusters interpretáveis
- Saída: `cluster_profiles.csv` + nomes customizados (`acm_names.json`)

Base consolidada final: `consolidated_enriched.parquet` (23.716 registros × 286 colunas) com:
- Tópicos BERTopic (meta_tema_principal, macro_tema)
- Clusters ACM
- Quality flags (speeder, straightliner, usable)

### 2.6 Profiling estatístico por meta-tema (NB 25)

"Quem fala o quê?" — perfil demográfico/comportamental dos respondentes por meta-tema:

| Técnica | Variáveis | Output |
|---|---|---|
| Resíduos padronizados de Pearson | Categóricas (tier, plano, cobranded, região) | Heatmap MTs × variáveis |
| Cohen's d | Numéricas (NPS, tempo cadastro) | Tamanho de efeito |
| Radar chart | Top MTs | Perfil comparativo visual |
| Cartões de identidade | Todos os MTs | Ficha por meta-tema |

### 2.7 Classificação temporal de temas (NB 20)

| Classe | Critério | Ação |
|---|---|---|
| EMERGENTE | Crescendo >0.3%/wave | Prioridade alta |
| CRÔNICO ESTÁVEL | Estável ±0.3%/wave | Longo prazo |
| EM DECLÍNIO | Caindo <-0.3%/wave | Monitorar |

### 2.8 Coocorrência de temas (NB 21)

Matrizes de coocorrência + métricas de lift entre meta-temas. Identificação de temas que "andam juntos" na mesma resposta ou no mesmo respondente. Sankey de coocorrência como visualização principal.

### 2.9 Análise de gap Conhecimento × Uso (Série 60)

**Funil por benefício** (Q8=conhece, Q9=usa):

| Benefício | Gap exemplo |
|---|---|
| Reserva Gratuita | -20pp (50% conhecem, 30% usam) |
| Conta Família | Quase invisível em todos os segmentos |

**5 hipóteses sobre o gap:**

| H | Nome | Exemplo de meta-tema |
|---|---|---|
| H1 | Não Entende | Benefícios Inacessíveis |
| H2 | Não Entrega | Economia das Milhas |
| H3 | Não É Pra Ele | Crise Diamante |
| H4 | Muito Difícil | Colapso Operacional |
| H5 | Esquece | Desengajamento Progressivo |

**Decomposição do gap:**
- `contrib_pp = (overall_conv - seg_conv) × (seg_n / total_n) × 100`
- Resultado: **81% estrutural, 19% acionável**
- Melhor dimensão única (evita dupla contagem entre variáveis correlacionadas)

**Regressão logística (NB 62):**
- `statsmodels.Logit(use ~ tier + plano + tempo + cobranded + familia + sexo + região + fx_idade)`
- 8 dimensões, filtra quem conhece (`aware=True`), n≥100
- Forest plot com OR + IC 95%
- Key finding: **<1 ano de cadastro aparece em 3 benefícios com OR 0.18-0.40**

**Segundas barreiras (NB 61):**
- H2 domina 52-91% em todos os benefícios
- Residual = remove H2 e renormaliza
- Segunda barreira por benefício: Reserva→H4, Descontos→H5, Família→H3, Turbinadas→H1

### 2.10 Club vs Churn — análise preditiva (NB 40-44)

| Notebook | Análise |
|---|---|
| `40-linkagem` | Linkagem de respondentes ativos × cancelados (e-mail, nº Smiles) |
| `44-profiling-cruzado` | "Pares espelhados" — mesmo tema em bases diferentes |

**Pares espelhados:**
- Compara meta-temas conceitualmente semelhantes entre Club e Churn
- Classifica como **SIMILAR** (problema estrutural, independe do ciclo de vida) ou **DIVERGENTE** (perfis diferentes em fases diferentes)
- Temas exclusivos do Club = potenciais "freios ao churn"
- Temas exclusivos do Churn = potenciais "gatilhos de saída"

### 2.11 Key Driver Analysis (NB 24)

Identifica quais fatores mais impactam o NPS — priorização de recursos baseada em evidência.

### 2.12 Qualidade de dados (detecção de respondentes problemáticos)

| Flag | Método | Impacto |
|---|---|---|
| `Is_Speeder` | Tempo de resposta < threshold | Respostas rápidas demais → baixa qualidade |
| `Is_Straightliner` | `q10_response_std` = 0 (grids) | Padrão repetitivo → desengajamento |
| `Is_Hard_Bounce` | Email rejeitado permanentemente | Desperdício de budget |
| `Q*_usable` | Comprimento + filtro NLP | Textos muito curtos/inúteis |
| Zombie Bounces | Hard bounces recorrentes | Risco reputacional de entregabilidade |

---

## 3. Metodologia

### 3.1 Quatro níveis analíticos do Observatório

| Nível | Unidade de análise | Pergunta central |
|---|---|---|
| **Distribuição** | Evento de envio | O email chegou e converteu? |
| **Preenchimento** | Sessão de resposta | O questionário funciona? |
| **Inferência** | Amostra consolidada | O dado é confiável? |
| **Cobertura** | Cliente único | Estamos saturando a base? |

### 3.2 Dimensões transversais

| Dimensão | Foco |
|---|---|
| Ciclos (Waves) | Evolução temporal por onda |
| Invites & Reminders | Eficiência por tipo de envio |
| Cohorts | Comportamento por safra de entrada |
| Domínios & Bounces | Entregabilidade por provedor de email |

### 3.3 Análise qualitativa com LLMs — arquitetura de 4 camadas

| Camada | Execução | Output |
|---|---|---|
| **P1: Individual** | 14 terminais paralelos, 1 por meta-tema | `.md` (leitura humana) + `.json` (validação programática) |
| **P2: Cruzamento** | 1 análise consolidada | 5 macro-temas, jornadas, conexões causais |
| **P3: Narrativas** | 1 por macro-tema | Storytelling integrado com verbatims |
| **P4: Síntese executiva** | 1 global | Paradoxo central, tensões estruturais, meta-padrões |

**Estrutura do output P1 (10 seções):**
1. Visão geral — métricas, distribuição, coocorrências
2. Análise por tópico — cada tópico ORIGINAL com pain points e verbatims
3. Sub-tópicos LINKED
4. Nichos
5. "O que une" — tabela de dimensões (Entrada/Retenção/Saída)
6. Síntese executiva
7. Pain points consolidados — frequência e sentimento
8. Sugestão de nome — 3 opções + justificativa
9. Recomendações — priorizadas com KPIs
10. Observação final — hipóteses a validar

**Validação:** JSON estruturado alinhado com MD, checklist de completude, metadata com `cobertura_estimada: 100%`.

### 3.4 Funil de métricas — 7 estágios com benchmarks

| Métrica | Fórmula | Benchmark |
|---|---|---|
| Delivery Rate | (Enviados - Bounces) / Enviados | ≥98% |
| Open Rate | Abertos / Entregues | ≥25% |
| CTR | Cliques / Entregues | 2-5% |
| CTOR | Cliques / Abertos | 10-20% |
| Start Rate | Engajados / Abertos | ≥15% |
| Completion Rate | Concluídos / Iniciados | ≥80% |
| Conversion Rate | Concluídos / Enviados | ≥5% |

### 3.5 Wave Logic e Cohort

- **Wave Logic:** Atribuição temporal pela data do disparo, não da resposta
- **Non-Destructive Tagging:** Flags em vez de exclusão
- **Cohort:** Segmento por tempo de primeira aparição na base (inteiro sequencial)
- **Transaction_Id:** Vincula Invite → Reminder

### 3.6 Satisficing e viés de resposta

Detecção de respondentes desengajados (satisficing) como tema de pesquisa aplicado: speeders, straightliners, respostas extremas. 6 conversas dedicadas com AIs sobre este tópico.

### 3.7 Fundamentação metodológica

- **Bricolagem metodológica** (Denzin & Lincoln) — pesquisador como bricoleur
- **Crossover Mixed Analysis** — técnicas quantitativas sobre dados qualitativos
- **Realismo Crítico** — dado como construção interpretativa sobre realidade material
- **Transparência como imperativo** — gesto interpretativo documentado e rastreável

### 3.8 Checklist de melhorias analíticas (roadmap de rigor)

10 blocos de melhoria documentados em `CHECKLIST_MELHORIAS_ANALITICAS.md`:
1. Governança metodológica (protocolo analítico versionado)
2. Estabilidade de BERTopic (ARI/NMI/Jaccard entre seeds, bootstrap, coerência c_v/c_npmi)
3. Temporal com incerteza (IC95% do slope, não só heurística)
4. Coocorrência com IC via bootstrap para lift + FDR
5. Profiling com ajuste de múltiplas comparações + modelo multivariado
6. Power analysis padronizada + sensibilidade a exclusão de speeders
7. Confiabilidade qualitativa (concordância humano vs LLM, kappa)
8. Comparabilidade cross-project (dicionário canônico, normalização)
9. Monitoramento analítico contínuo (drift temático, scorecard)
10. Definição de pronto: todo insight com efeito + incerteza + nível de confiança

---

## 4. Stack Técnico

| Componente | Tecnologia |
|---|---|
| Runtime | Python 3.14 |
| Dados (Observatório) | Polars |
| NLP/ML | BERTopic, HDBSCAN, UMAP, sentence-transformers (MiniLM 384d), scikit-learn |
| Topic Modeling alternativo | NMF (sklearn) para campos "Outros" |
| Embeddings | MiniLM-L6-v2 (384 dimensões) |
| Estatística | scipy, statsmodels (Logit, Cox PH, Kaplan-Meier, GLM binomial) |
| Segmentação | ACM via prince + K-Means |
| Visualização | Plotly (interativo), kaleido (PNG estático), NetworkX (grafos) |
| Docs/Reports | Quarto (.qmd → HTML/PDF/RevealJS/GFM) |
| Storage | Parquet (Polars + PyArrow) |
| IDE | Positron |
| AI Integration | Claude.ai (P1-P4), Claude Code, Codex, Gemini CLI |
| Fonte de dados | Qualtrics exports (Distribution + Responses) |
| Device | Apple Silicon (MPS para torch) |

---

## 5. Achados principais

### 5.1 Club Smiles
- NPS salta de negativo para ~40 quando membro diz atingir seu objetivo (Q6)
- Motivo "Outros" tem o pior NPS (-23) e cresce em tiers premium
- Reserva gratuita: maior gap de conversão (-20pp)
- Satisfação com benefícios despenca quando membro não atinge objetivo (Descontos: 3.91→2.85)
- <1 ano de cadastro: OR 0.18-0.40 em 3 benefícios (vulnerabilidade de onboarding)
- 81% do gap é estrutural, 19% acionável

### 5.2 Club vs Churn
- Temas espelhados com perfis SIMILAR (problema estrutural) vs DIVERGENTE (ciclo de vida)
- Tiers premium conhecem mais benefícios mas conversão não acompanha proporcionalmente
- Membros com cartão cobranded GOL Smiles têm taxas de uso consistentemente mais altas

### 5.3 Cross-project
- 4 dimensões de frustração emergentes: custo de resgate, proposta de valor, comunicação, experiência operacional
- Detratores falam mais de custo de resgate e atendimento (distribuição temática por grupo NPS)

---

## 6. Interação com AI durante a construção

235 conversas com 10 plataformas AI diferentes, 7.612 mensagens, período jul/2025 – mar/2026.

| Sub-projeto | Conversas | Msgs | Escopo |
|---|---|---|---|
| TQSA | 135 | 5.129 | Pipeline de surveys, templates, funil |
| DeepVoC | 22 | 466 | BERTopic, qualitativa, bridge |
| Power Analysis | 10 | 31 | Dimensionamento amostral |
| Sobrevivência Surveys | 9 | 122 | Kaplan-Meier, Cox PH |
| SAQP/TSQA | 8 | 479 | Qualidade de pesquisa |
| Observatório (core) | 7 | 511 | Infraestrutura, CLI tools |
| Qualia Survey | 6 | 223 | Conceitos de survey design |
| Satisficing | 6 | 90 | Viés de resposta, respondentes desengajados |
| Cobranded | 3 | 167 | Cartão co-branded específico |

---

## 7. Estrutura dos repositórios

```
observatorio-voc/
├── qualtrics/pipeline/     — Pipeline de consolidação (readers, join, enrich, flags)
├── src/
│   ├── deepvoc_bridge.py   — Bridge para consumir outputs do DeepVoC
│   ├── survey_results.py   — SurveyConfig + SurveyAnalyzer (motor dos reports)
│   └── outros_analysis.py  — NMF Topic Modeling para campos "Outros"
├── projects/{COB,Club,SHOP,VoeBiz,Churn_Club,COB_Inativos}/
│   ├── input/              — distribution.csv, responses.csv, meta.yaml
│   └── report/             — index.qmd, consolidated.parquet, notebooks de análise
├── templates/              — Dashboard, waves-v12, slides, survey-results
├── utils/                  — Export (static, PDF, MD, LLM-friendly), merge, migrate
├── docs/                   — Metodologia por nível (distribuição, preenchimento, inferência, cobertura)
├── renders/                — Exports markdown + imagens curadas
├── power/                  — Calculadora power analysis (RevealJS)
└── setup.yaml              — Configuração central de todos os projetos

DeepVoC/
├── src/
│   ├── pipeline.py         — CLI automatizado
│   ├── config.py           — get_project_paths()
│   ├── yaml_config.py      — Parser do setup.yaml
│   ├── embeddings.py       — Funções de embedding
│   ├── nlp_filters.py      — Filtros de texto para NLP
│   └── plotly_config.py    — Config de export PNG
├── projects/{club,cob,churn,shop,voebiz,inativos}/
│   ├── config.py + column_mapping.py
│   ├── input/              — Parquets de entrada
│   ├── data/{corpus,embeddings/minilm,pipeline_unificado/minilm}/
│   ├── export/             — TXTs por meta-tema para análise com LLMs
│   ├── analysis/qualitative/ — Instruções auto-geradas para Claude.ai
│   └── report/             — 20+ notebooks Quarto (série 01-65)
├── projects/club_vs_churn/ — Análise preditiva ativos × cancelados
├── projects/cross_project/ — Visão unificada 6 projetos
├── docs/                   — Guias, referência, metodologia, artigos
└── setup.yaml              — Fonte de verdade (projetos, colunas, perguntas)
```

---

*Documento gerado em 16/abr/2026 para alimentar NotebookLM e cruzar com requisitos de TCC em Data Science.*
