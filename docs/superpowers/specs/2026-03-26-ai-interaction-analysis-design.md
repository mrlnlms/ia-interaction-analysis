# AI Interaction Analysis — Design Spec

## Objetivo

Estudo longitudinal da interacao entre o usuario e chatbots de AI (Claude.ai, ChatGPT, Qwen, Claude Code) ao longo de 3-4 meses de dados. Serve como playground de data science para praticar ETL, SQL, NLP, EDA e feature engineering com dados reais e pessoais.

## Stack

- **Linguagem:** Python 3.12+
- **Banco:** DuckDB (analise SQL embutida, leitura nativa de parquet)
- **Transformacao:** pandas
- **Documentos:** Quarto (.qmd)
- **IDE:** Positron
- **NLP:** a definir durante EDA (tiktoken, langdetect, etc.)

## Arquitetura

Monorepo com fluxo: Raw JSON → Parser (por fonte) → Parquet padronizado → Schema unificado (DuckDB) → Analises QMD.

```
AI-Interaction-Analysis/
├── data/
│   ├── raw/              # JSONs originais, intocados (gitignored)
│   ├── processed/        # Parquet por fonte, ja no schema unificado
│   └── unified/          # Parquet merged de todas as fontes
├── src/
│   ├── parsers/          # Um parser por fonte (claude_ai, chatgpt, qwen, claude_code)
│   ├── schema/           # Definicao do schema unificado
│   └── features/         # Feature engineering
├── notebooks/            # QMDs de analise (EDA, longitudinal, comparativa)
├── docs/                 # Documentacao do projeto, decisoes
├── tests/                # Testes dos parsers e transformacoes
└── pyproject.toml        # Dependencias
```

### Dados

- `data/raw/` contem os exports originais de cada plataforma, em seus formatos nativos (JSON, JSONL, etc.). Gitignored — dados pessoais nao vao pro repositorio.
- `data/processed/` contem parquets individuais por fonte (ex: `claude_ai_messages.parquet`), ja convertidos pro schema unificado.
- `data/unified/` contem o merge de todos os parquets processados em um unico arquivo por tabela. E o que as analises consultam.

### Parsers

Cada fonte de AI tem um parser em `src/parsers/` que:
1. Le o formato proprietario (JSON do Claude.ai, JSON do ChatGPT, etc.)
2. Extrai conversas e mensagens
3. Mapeia para o schema unificado
4. Salva como parquet em `data/processed/`

## Schema do Banco

### Tabela `conversations`

| Campo | Tipo | Descricao |
|---|---|---|
| conversation_id | TEXT (PK) | ID unico, prefixado pela fonte (claude_xxx, gpt_xxx) |
| source | TEXT | claude_ai, chatgpt, qwen, claude_code |
| title | TEXT | Titulo da conversa (quando disponivel) |
| created_at | TIMESTAMP | Inicio da conversa |
| updated_at | TIMESTAMP | Ultima mensagem |
| message_count | INT | Total de mensagens |
| model | TEXT | Modelo usado (quando disponivel) |

### Tabela `messages`

| Campo | Tipo | Descricao |
|---|---|---|
| message_id | TEXT (PK) | ID unico |
| conversation_id | TEXT (FK) | Referencia a conversa |
| source | TEXT | claude_ai, chatgpt, qwen, claude_code (denormalizado pra evitar JOINs) |
| sequence | INT | Ordem da mensagem na conversa (garante ordenacao deterministica) |
| role | TEXT | user, assistant, system |
| content | TEXT | Texto da mensagem |
| model | TEXT | Modelo que gerou a resposta (conversas podem trocar de modelo) |
| created_at | TIMESTAMP | Timestamp da mensagem |
| token_count | INT | Estimativa de tokens (calculado) |
| word_count | INT | Contagem de palavras (calculado) |
| language | TEXT | Idioma detectado (calculado) |

### Tabela `claude_code_events`

Tabela auxiliar 1:N com messages, captura tool calls e acoes do Claude Code.

| Campo | Tipo | Descricao |
|---|---|---|
| event_id | TEXT (PK) | ID unico |
| message_id | TEXT (FK) | Referencia a mensagem |
| source | TEXT | claude_code (denormalizado, consistencia com messages) |
| event_type | TEXT | tool_call, bash_command, file_read, file_edit, file_write, grep, glob, agent_spawn |
| tool_name | TEXT | Nome da ferramenta usada |
| file_path | TEXT | Arquivo envolvido (quando aplicavel) |
| command | TEXT | Comando executado (bash) |
| duration_ms | INT | Duracao da execucao (se disponivel) |
| success | BOOLEAN | Se a operacao teve sucesso |
| metadata_json | TEXT | Demais dados em JSON (DuckDB consulta JSON nativamente) |

### Tabela `conversation_projects`

Associa conversas a projetos do usuario. Relacao N:N (uma conversa pode tocar varios projetos).

| Campo | Tipo | Descricao |
|---|---|---|
| conversation_id | TEXT (FK) | Referencia a conversa |
| project_tag | TEXT | Nome do projeto (ex: mirror-notes, qda, ai-analysis) |
| tagged_by | TEXT | manual, nlp_suggested, nlp_confirmed |
| confidence | FLOAT | Score de confianca (quando tagged_by = nlp_suggested) |

Fluxo de tagging:
1. NLP sugere tags via topic modeling/embeddings (`nlp_suggested`, com confidence)
2. Usuario revisa e confirma (`nlp_confirmed`) ou corrige (`manual`)
3. Tags manuais podem ser adicionadas a qualquer momento

### Relacionamentos

```
conversations 1───N messages 1───N claude_code_events
conversations 1───N conversation_projects
```

## Features Candidatas

Calculadas durante feature engineering (ciclo iterativo com EDA):

- `token_count` / `word_count` — tamanho das mensagens
- `language` — idioma detectado (pt, en)
- `response_time` — intervalo entre user e assistant
- `conversation_depth` — numero de turnos
- `topic_tags` — classificacao tematica via NLP/clustering
- `complexity_score` — proxy de complexidade (a definir)

## Lentes de Analise

1. **Longitudinal** — evolucao dos padroes de uso ao longo dos meses (frequencia, temas, complexidade, idioma)
2. **Comparativa entre AIs** — diferencas de estilo, verbosidade, distribuicao de temas por plataforma
3. **Claude Code especifica** — ferramentas mais usadas, padroes de workflow, evolucao dos projetos
4. **Linguistica** — proporcao pt/en, code-switching, tamanho medio por fonte

## Fases de Construcao

Construcao incremental e iterativa:

1. **Inventario dos dados** — examinar cada fonte, mapear campos, entender diferencas
2. **Modelagem do schema** — validar/ajustar o schema proposto com dados reais
3. **ETL** — parsers por fonte, geracao de parquets
4. **EDA inicial** — explorar distribuicoes, padroes, anomalias
5. **Feature engineering** ⟷ **EDA** (ciclo iterativo)
6. **Analises tematicas** — longitudinal, comparativa, linguistica

## Decisoes Tecnicas

- **DuckDB sobre SQLite:** dados sao analiticos (ler muito, escrever pouco). DuckDB e otimizado pra consultas em massa e le parquet nativamente.
- **Parquet sobre CSV/JSON:** compressao eficiente, tipagem forte, leitura colunar. Essencial com 250MB+ de dados.
- **metadata_json como escape valve:** campos raros ficam em JSON ao inves de virar colunas, mantendo o schema limpo. DuckDB consulta JSON nativamente.
- **Prefixo no conversation_id:** evita colisoes entre fontes sem precisar de tabela de lookup.
- **`source` denormalizado em messages e events:** evita JOINs frequentes em queries analiticas. Tradeoff aceitavel pra workload read-heavy.
- **`model` em messages (nao em conversations):** conversas podem trocar de modelo mid-conversation. O campo em `conversations` vira apenas informativo/resumo.
- **`sequence` em messages:** garante ordenacao deterministica mesmo quando timestamps sao identicos ou ausentes.

## Escopo v1

- **Fora de escopo:** attachments, imagens, artifacts e arquivos enviados nas conversas. Apenas o conteudo textual das mensagens e processado.
- **Estrategia de atualizacao:** full re-processing (re-exportar e re-processar tudo). Nao ha pipeline incremental na v1.
