# Timezone fix — historico (13/abr/2026)

Registro de como um bug de TZ passou despercebido por dois meses e como foi detectado durante o resgate narrativo do dia do post LinkedIn.

## O que estava errado

**Dois problemas empilhados.**

### 1. Parsers gravando em UTC-naive em vez de BRT

Todos os parsers recebiam timestamps com TZ explicito (chatgpt `Z`, claude_ai `Z`, gemini ISO com offset, qwen/chatgpt em epoch unix) e passavam por `pd.Timestamp(value)`, que criava objetos tz-aware. Ao salvar em parquet, o Pandas normalizava tz-aware para UTC e perdia o label — resultado: **os parquets armazenavam horas em UTC, nao em BRT**.

Nao afetava analises temporais internas (diferencas entre mensagens ficavam corretas) mas **qualquer leitura humana dos horarios estava 3h errada**. Um prompt colado "12:38" no parquet era 09:38 BRT real.

### 2. Gemini acc-1 (conta pessoal) exportado com offset `+03:00`

Descoberto quando o offset `+03:00` apareceu no raw `gemini-enriched.json` da conta pessoal. Varredura das 45 conversas dessa conta (mai/2025 — mar/2026) mostrou que **todas** tinham `+03:00`. A conta-2 (trabalho) tinha `-03:00` corretamente. Impossivel 11 meses seguidos em Moscou — bug sistematico do scraper Playwright em uma conta especifica do MyActivity. O horario em si estava correto (09:40 BRT), mas o offset gravado era o errado.

Aplicado + o bug do item 1, uma conversa "09:40 +03:00" virava 06:40 UTC naive, lida como se fosse 06:40 BRT — resultado no parquet: 03h40 na madrugada. Criou a ilusao de que o Marlon trabalhou o post LinkedIn de madrugada.

## Por que passou sem ver

- **Os testes validavam contra `pd.Timestamp("2025-08-01T10:00:00Z")`** (UTC explicito) — entao a semantica "UTC naive" passava: o valor armazenado batia com o valor do test fixture, porque ambos eram UTC.
- **Grande parte das analises usa diferencas relativas** (intervalos, streamgraphs, clustering) — horario absoluto nao era necessario.
- **Ate 13/abr nenhuma analise olhou a hora humana cruzando plataformas**. Quando o resgate narrativo do post LinkedIn tentou reconstruir a cronologia, a distorcao ficou obvia: gemini acc-1 aparecia 3h antes da primeira claude_ai, quebrando a logica da sequencia.
- **O bug `+03:00` da conta pessoal era silencioso** porque os parsers ainda conseguiam parsear a string ISO. Ninguem compara explicitamente o offset entre contas.

## Como foi detectado

Resgate do 25/fev/2026 (dia do post LinkedIn `/insights`). Query mostrou:

| UTC naive no parquet | Source |
|---|---|
| 06:40:43 | gemini acc-1 |
| 11:13:52.281 | claude_ai |
| 12:38:27.901 | chatgpt |

O tom das mensagens nao batia com o horario. A claude_ai 11:13 tinha "cara olha isso aqui que doidera kkk" — tom de descoberta. Se gemini acc-1 tinha ido antes (06:40 UTC), como ele ja estava com o post pronto antes da descoberta?

Cruzando raws:
- chatgpt: `2026-02-25T12:38:27.901933Z` (UTC explicito)
- gemini acc-1: `2026-02-25T09:40:43+03:00`
- gemini acc-2: `2026-02-25T11:07:12-03:00`

Descoberta em cascata: (1) parsers salvam em UTC-naive, (2) gemini acc-1 tem offset errado no raw.

## Correcao

**Commit: `src/parsers/base.py::_ts`** — helper reescrito:

```python
@staticmethod
def _ts(value) -> pd.Timestamp:
    if value is None: return pd.NaT
    if isinstance(value, (int, float)):
        ts = pd.Timestamp(value, unit="s", tz="UTC")
    else:
        ts = pd.Timestamp(value)
        if ts.tz is None:
            ts = ts.tz_localize("UTC")
    return ts.tz_convert("America/Sao_Paulo").tz_localize(None)
```

**Parsers unificados** (6 arquivos) — removidos usos diretos de `pd.Timestamp(..., unit="s")`, `_to_utc`, `_parse_ts`, `.fromtimestamp`. Tudo via `self._ts(...)`.

**Patch gemini acc-1** — `gemini.py::_fix_tz` troca `+03:00` por `-03:00` quando `account == "pessoal"`. Feio mas correto — o scraper nao sera reexecutado (conversas sao historicas).

**Tests** — 8 asserts atualizados pros novos valores BRT, 3 tests novos cobrindo: ISO+TZ, ISO+Z, epoch int.

## Impacto no resgate narrativo

Antes do fix, a cronologia do 25/fev sugeria trabalho de madrugada no gemini acc-1 antes das conversas matinais — linha historica incoerente. Depois do fix, a sequencia fica:

| BRT real | plataforma |
|---|---|
| 08:13 / 08:28 | claude_ai — primeira partilha do `/insights` |
| 09:38 → 10:12 | rodada 1 (v5) em chatgpt/qwen/deepseek/perplexity |
| **09:40 → 12:50** | **gemini acc-1 em paralelo** — trabalho do v6 ao v10+ |
| 11:02 → 11:09 | rodada 2 (novo gancho) em 5 AIs em 25 segundos |
| 12:50 | perplexity fechamento |

Agora a sequencia e logica: sessao longa no gemini trabalhando o texto, em paralelo com duas rodadas comparativas de critica. Padrao multi-clauding (que o proprio `/insights` tinha identificado no perfil do usuario).

## Pendencias

- **Bug do merge acumulativo** (`src/merge.py:54`): `drop_duplicates` mantem a **primeira** ocorrencia. Com merge incremental, dados antigos prevalecem sobre novos. Teve que apagar `data/unified/` antes do rerun pra correcao pegar. Corrigir pra `keep="last"`.
- **Parser gemini perdeu anexos no turn 1 de algumas conversas** — caso conhecido: `pessoal_4673fe8a21201b6d`, user msg 1 deveria ter rascunho v5 do post (~1.8k chars), exportou 39 chars. Investigar se acontece sempre que turn 1 tem imagem/doc, ou aleatorio.
- **v1-v4 do post** nao estao em conversa AI nenhuma — foram criados em editor externo (Obsidian? Nota local?). A "v0" escapa do dataset por design.

## Fix 2 (13/abr) — Claude Code subagents orfas

Durante o mesmo resgate narrativo, descoberta segunda camada: a sessao CC `0dab980f-f0a4-4b5b-84bc-8d39604338e5` (berco do post, 24/fev 18:10 BRT, onde nasce o prompt "cara, tem uma ferramenta aqui que chama insights") tinha JSONL raiz **ausente** — so sobraram `subagents/` + `session-meta/` + `facets/`.

Varredura do filesystem revelou que **nao era caso unico**: **354 sessoes CC orfas** (parent JSONL sumido), concentradas em **13/jan → 28/fev/2026**, com **1.713 subagents** (173 MB) **silenciosamente descartadas** pelo parser.

### Causa

1. **Upstream (Claude Code)**: bug em versao antiga do CC nao persistia o JSONL raiz quando a sessao rodava subagents. A partir de ~01/mar/2026, zero orfas novas — fix deles.
2. **Parser (nosso)**: `claude_code.py:27-38` iterava `project_dir.glob("*.jsonl")` primeiro e so visitava `<uuid>/subagents/` se o parent existisse. Pastas sem raiz nunca eram tocadas.

### Distribuicao das orfas

- **observatorio-voc**: 138
- **code-maker-v2**: 69
- **DeepVoC**: 63
- **Sentiment-Club**: 57
- outros (qualia, CHURN-AUTO, home, etc): 27

Exatamente os projetos ativos de cliente no pico do 5/fev (79 sessoes) e 10/fev (43 sessoes).

### Fix

`claude_code.py::parse()` agora faz duas passagens por projeto:
1. JSONLs raiz (como antes) + subagents correspondentes
2. **Pastas `<uuid>/subagents/` orfas** (sem JSONL raiz) → reconstroi stub via `_reconstruct_orphan_parent`

`_reconstruct_orphan_parent` le `~/.claude/usage-data/session-meta/<uuid>.json` — que sobreviveu e contem:
- `first_prompt` (texto completo do primeiro prompt do usuario)
- `start_time`, `duration_minutes`, `user_message_timestamps`
- `user_message_count`, `assistant_message_count`, `tool_counts`
- `project_path`

Stub tem:
- `conversation_id = uuid` (sem prefixo — valido como FK pras subagents)
- `title = "[orphan parent — N msgs originais, JSONL perdido]"` (sinaliza lacuna sem quebrar schema)
- `message_count = user + assistant` (contagem real, mesmo que o texto nao exista)
- 1 Message user com o `first_prompt` recuperado
- `interaction_type = "human_ai"`

### Impacto

- **+352 sessoes human_ai (stubs)**: 474 → **826**
- **+1.723 subagents (ai_ai)**: 1.767 → **3.490** (1.706 ligadas diretamente aos stubs; 17 reclassificadas via paths normais entre live+copied)
- **+2.075 sessoes CC totais**: 2.241 → **4.316**
- First prompts de todas as 352 orfas agora pesquisaveis (era 100% invisivel)
- Berço do post LinkedIn (`0dab980f`) visivel no dataset com o prompt de descoberta intacto

### Como identificar stubs nas queries

```sql
-- Stubs orfas (sessoes com JSONL raiz perdido)
WHERE title LIKE '[orphan parent%'

-- Sessoes CC com conteudo completo (exclui stubs)
WHERE source='claude_code' AND interaction_type='human_ai'
  AND (title IS NULL OR title NOT LIKE '[orphan parent%')
```

Cuidado: `message_count` do stub = total original (user+assistant do session-meta), **não** conta as msgs efetivamente no banco (que sao 0 ou 1 — so o `first_prompt`). Pra contar msgs reais: `SELECT COUNT(*) FROM messages WHERE conversation_id = ?`.

### Limitacao

As **mensagens intermediarias** das sessoes orfas (entre first_prompt e conclusao) **continuam perdidas** — so o first_prompt + stats + subagents sao recuperaveis. O stub e um marcador honesto, nao um resgate completo.
