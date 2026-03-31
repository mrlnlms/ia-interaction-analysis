# episode_id — Comparative Prompting

## O que e

Identifica episodios onde o mesmo prompt (ou muito similar) foi enviado a multiplas plataformas de AI no mesmo dia. Indica comportamento de "AI shopping" — comparar respostas de diferentes modelos pro mesmo problema.

## Origem

Descoberto no notebook `08-eda-unified.qmd`, secao 5. Resultado: 863 pares com similaridade >=70%, agrupados em episodios unicos.

## Logica atual (notebook 08)

### Passo 1: Selecionar mensagens candidatas

```sql
SELECT message_id, conversation_id, source, content, created_at
FROM messages
WHERE role = 'user'
  AND created_at IS NOT NULL
  AND content IS NOT NULL
  AND LENGTH(content) > 20
```

Filtros:
- Apenas mensagens do usuario (role=user)
- Com timestamp e conteudo
- Conteudo >20 caracteres (elimina "ok", "sim", etc.)

### Passo 2: Identificar dias com 2+ plataformas

Agrupa por dia (`created_at.date`), filtra dias com mensagens em 2+ fontes diferentes.

### Passo 3: Comparar pares cross-plataforma

Para cada dia com 2+ fontes:
- Gera todas as combinacoes de pares de fontes (ex: claude_ai x chatgpt)
- Compara cada mensagem da fonte A com cada mensagem da fonte B
- Usa `rapidfuzz.fuzz.ratio()` nos primeiros 500 caracteres
- Threshold: >= 70% de similaridade

### Passo 4: Agrupar em episodios

Dentro de cada dia, agrupa matches por conteudo similar (threshold 80% nos primeiros 200 chars) pra deduplicar — se o mesmo prompt matchou com 3 plataformas, e 1 episodio com 3 plataformas, nao 3 pares separados.

## Numeros (Fase 1, 30/mar/2026)

- 863 pares com similaridade >= 70%
- Score medio: 91.6%
- Pares mais frequentes: ChatGPT x Claude.ai (184), ChatGPT x Qwen (111), DeepSeek x ChatGPT (102)
- Timeline: ago/2024 (primeiros pares) → pico fev/2026

## Limitacoes e pontos de atencao

### 1. Janela temporal fixa (mesmo dia)
A logica usa `created_at.date` — se o usuario enviou o prompt as 23:59 numa plataforma e 00:01 na outra, nao detecta. Considerar janela de +-1 dia ou janela deslizante.

### 2. Truncamento a 500 chars
`fuzz.ratio(content[:500], ...)` — prompts longos podem ter diferenca apos os primeiros 500 chars. Na pratica, a maioria dos prompts comparados e curta, mas vale validar.

### 3. Complexidade O(n^2) por dia
Compara todas as mensagens de cada fonte com todas das outras. Com os dados atuais da Fase 1 (~45k msgs) e rapido. Com CLIs (+115k msgs), pode ficar lento. Considerar:
- Pre-filtrar por tamanho similar de conteudo
- Usar TF-IDF + cosine similarity em vez de fuzz.ratio pra volume maior
- Ou manter fuzz.ratio mas so pra fontes web (CLIs raramente tem comparative prompting — sao sessoes de trabalho, nao perguntas)

### 4. Apenas fontes web fazem sentido
Comparative prompting e um padrao de plataformas de chat (mesma pergunta pro ChatGPT, Claude, Qwen). CLIs (Claude Code, Codex, Gemini CLI) sao sessoes de trabalho com ferramentas — nao faz sentido comparar prompts entre elas. O enrichment deve filtrar `WHERE source NOT IN ('claude_code', 'codex', 'gemini_cli')`.

### 5. Subagents (ai_ai) devem ser excluidos
Mensagens de subagents sao delegacoes AI-AI, nao prompts do usuario. Filtrar `WHERE interaction_type = 'human_ai'` (via join com conversations) ou simplesmente excluir as fontes CLI.

### 6. Threshold 70% pode ser revisado
O threshold de 70% foi escolhido no EDA. Pode gerar falsos positivos em prompts curtos genericos ("explique X"). Vale validar uma amostra dos pares com score entre 70-80% pra calibrar.

### 7. Episode_id precisa ser estavel entre runs
Se o enrichment roda no pipeline (pos-merge), o episode_id de um par nao pode mudar entre runs. Usar hash deterministico do conteudo + dia como ID, nao um contador sequencial.

## Output esperado

Tabela `enrichment_episodes` (ou coluna em messages):

| Campo | Tipo | Descricao |
|---|---|---|
| message_id | str | FK pra messages |
| episode_id | str | Hash unico do episodio (ex: sha256 do content[:200] + day) |
| episode_score | float | Score de similaridade do par |
| episode_platforms | str | Plataformas envolvidas (ex: "chatgpt,claude_ai") |

## Status

- [x] EDA no notebook 08 (863 pares detectados)
- [ ] Validar amostra de pares 70-80% (calibrar threshold)
- [ ] Decidir: coluna em messages.parquet ou tabela separada
- [ ] Implementar em `src/features/` como funcao
- [ ] Integrar no pipeline (pos-merge)
- [ ] Testar com dados completos (incluindo CLIs pra verificar que sao excluidos)
- [ ] Re-rodar notebook 08 pra confirmar numeros apos produtizacao
