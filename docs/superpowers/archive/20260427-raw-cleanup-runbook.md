# Raw cleanup runbook

Plano operacional pra fechar `data/raw/` plataforma a plataforma — extractor → reconciler → teste incremental → limpa de antigos → baseline única → DVC.

**Estado em 2026-04-27.** Atualizar a cada plataforma fechada.

---

## Workflow padrão por plataforma

Pra cada plataforma, executar nesta ordem. Não passar pra próxima sem fechar a atual.

1. **Extractor proprietário entregue.** Captura full do servidor numa pasta `data/raw/<Source> Data <date>/` (ou `<Source>/account-N/<date>/`).
2. **Reconciler com `build_plan` entregue.** Compara enrichment local + timestamp servidor, marca deletadas como `preserved_missing`, copia unchanged, refetch onde mudou. Saída em `data/merged/<Source>/<date>/`.
3. **Teste incremental ao vivo.** Criar 1 chat novo + atualizar 1 chat antigo no servidor → rodar `<source>-export.py` → rodar `<source>-reconcile.py` → validar `added=1, updated=1, copied≈N, preserved_missing=0`.
4. **Validar baseline.** Última pasta capturada cobre 100% do servidor + reconciler preserva deletados localmente.
5. **Auditoria de raws antigos.** Pra cada pasta de formato anterior (bookmarklet, scraper DOM, export oficial, manual): comparar cobertura por hash. Identificar conteúdo único legacy (extrair antes) vs subset redundante (descartar direto).
6. **Limpa.** Mover antigos pra `data/raw/_trash/<source>-<date-cleanup>/` (não delete direto). Validar pipeline ainda roda. Se ok por ≥1 semana, delete final.
7. **Marcar plataforma como fechada** neste runbook + atualizar `docs/backlog.md`.
8. **DVC push** da pasta consolidada (`dvc add` + `dvc push`).

**Critério "ok pra limpar":**
- Reconciler validado em ≥1 ciclo incremental
- Baseline = pasta da última captura cobre o servidor
- Conteúdo legacy único extraído antes de descartar
- Sem dependência viva nos antigos (pipeline atual aponta pro novo)

---

## Decisões transversais já tomadas

- **Gemini antigo (DOM scraper) + novo (batchexecute):** preservar ambos. Hashes 100% diferentes (bytes), tipos diferentes (antigo perde extensões md/json, novo tem versões reduzidas). Não substituíveis. Decisão de descarte fica pendente até parser novo rodar e validar autoridade. Ver memory `project_gemini_extractor`.
- **NotebookLM `more.design` (594MB):** intocável + replicação obrigatória no DVC. Conta perdida — única cópia que existe. Ver memory `project_notebooklm_complete`.
- **Legacy com conteúdo único (NotebookLM):** extrair os arquivos únicos antes de descartar a pasta. 18 áudios em hello, 2 em marloon, 13 (todos) em more.design.
- **`data/raw/_trash/`:** plataformas movem antigos pra cá antes do delete final. Quarentena de ≥1 semana antes de remover.

---

## Estado por plataforma

### ChatGPT
**Extractor:** ✅ entregue (`src/extractors/chatgpt/`, 23/abr)
**Reconciler:** ✅ entregue (`src/reconcilers/chatgpt.py`, validado em incremental — `added=1, updated=1, copied=1160`)
**Teste incremental:** ✅ feito 23/abr
**Status:** **PRONTO PRA LIMPA**

Raws atuais:
- ✅ `ChatGPT Data 2026-04-23T12-40` (351MB) — autoritativa, com `assets/` + `project_sources/`
- 🗑️ `ChatGPT Data 2026-04-23` (113MB), `T12-16` (114MB), `T12-35` (114MB) — runs de teste sem assets
- 🗑️ `ChatGPT Discovery 2026-04-24` + `T11-45` (~104KB) — só discovery_ids
- ⚠️ `ChatGPT Data Mar 27 2026` (281MB) — bookmarklet antigo, decisão pendente até parser #29

Ações:
- [ ] Mover 4 runs de teste + 2 Discovery pra `_trash/` (~340MB)
- [ ] Decidir Mar 27 antigo após parser #29 rodar (bookmarklet vs raw novo)
- [ ] Validar `__Export Files from Projects/` (208KB, 2 mds): RIGOR já está em project_sources/ (diff cosmético); Deep Research métodos pendente do parser extrair Deep Research

---

### Claude.ai
**Extractor:** ✅ entregue (`src/extractors/claude_ai/`, 24/abr — 828 convs + 83 projects + 2.091 assets)
**Reconciler:** 🔴 **PENDENTE (#40)**
**Teste incremental:** 🔴 pendente
**Status:** **AGUARDANDO RECONCILER**

Raws atuais:
- ✅ `Claude Data 2026-04-24T19-44` (322MB) — autoritativa, run mais recente
- 🗑️ `Claude Data 2026-04-24T11-28` (322MB) — run anterior do mesmo dia
- ⚠️ `Claude Data Mar 26 2026` (304MB), `Mar 30 2026` (26MB), `Apr 18 2026` (30MB) — exports oficiais antigos, decisão pendente

Ações:
- [ ] Construir `src/reconcilers/claude_ai.py` (#40, padrão `build_plan`)
- [ ] Teste incremental ao vivo
- [ ] Mover T11-28 pra `_trash/` (322MB)
- [ ] Decidir 3 exports oficiais antigos após reconciler validar cobertura

---

### Gemini
**Extractor:** ✅ entregue (`src/extractors/gemini/`, batchexecute, 24/abr — 80 convs + 226 imagens em 2 contas)
**Reconciler:** 🔴 **PENDENTE (#46)**
**Teste incremental:** 🔴 pendente
**Status:** **AGUARDANDO RECONCILER**

Raws atuais (estrutura híbrida — antigo e novo na mesma pasta-pai):
- `Gemini Data/account-1/2026-04-24T12-33/` ✅ raw novo (47 convs + 138 imagens)
- `Gemini Data/account-1/MyActivity.html` + `attachments/` (105) + 3 JSONs ⚠️ raw antigo (DOM scraper, Mar 27)
- `Gemini Data/account-2/2026-04-24T12-36/` ✅ raw novo (33 convs + 90 imagens)
- `Gemini Data/account-2/<arquivos legacy>` ⚠️ raw antigo

Decisão registrada: **preservar antigo + novo.** Hashes 100% diferentes, tipos diferentes, conteúdo complementar.

Ações:
- [ ] Construir reconciler (`src/reconcilers/gemini.py`, padrão `build_plan`)
- [ ] Teste incremental ao vivo
- [ ] Manter ambos os formatos por enquanto

---

### NotebookLM
**Extractor:** ✅ entregue (3 contas, 9 tipos de outputs, lite-fetch incremental)
**Reconciler:** ✅ entregue (`src/reconcilers/notebooklm.py`, padrão `build_plan` + `FEATURES_VERSION`)
**Teste incremental:** ✅ feito (lite-fetch valida — 8min → 2min em re-run)
**Status:** **PRONTO PRA LIMPA (com cuidado)**

Raws atuais (15GB total — maior consumidor de espaço):

| Conjunto | Tamanho | Status |
|---|---|---|
| `_backups/NotebookLM-2026-04-24/` | 3.9GB | 🗑️ **100% subset do Data** |
| `hello/` 90 UUIDs legacy (Mar 30) | ~3.5GB | ⚠️ **18 áudios únicos** (extrair) |
| `hello/2026-04-24T14-18` | 3.8GB | ✅ full run, 36 hashes únicos vs T22-21 |
| `hello/2026-04-24T22-21` | 3.7GB | 🗑️ candidato (5 hashes únicos vs T14-18) |
| `hello/T23-54` + 4 parciais | ~140MB | 🗑️ incrementais sem assets |
| `marloon/` 48 UUIDs legacy | ~897MB | ⚠️ **2 áudios únicos** (extrair) |
| `marloon/T17-06` | 1.0GB | ✅ superset do T23-31 |
| `marloon/T23-31` | 1.0GB | 🗑️ subset, 0 exclusivos |
| `more.design/` 11 UUIDs legacy | 594MB | 🔒 **INTOCÁVEL** (conta perdida) |

Ações:
- [ ] Extrair 18 áudios únicos do hello legacy → consolidar em `<baseline>/_legacy_audios/hello/`
- [ ] Extrair 2 áudios únicos do marloon legacy → consolidar em `<baseline>/_legacy_audios/marloon/`
- [ ] Mover `_backups/` pra `_trash/` (3.9GB)
- [ ] Mover `marloon/T23-31` pra `_trash/` (1.0GB)
- [ ] Mover `hello/T22-21` + 5 parciais pra `_trash/` (~3.8GB)
- [ ] Mover 90 UUIDs legacy hello + 48 UUIDs legacy marloon pra `_trash/` após extração (~4.4GB)
- [ ] **NUNCA mover `more.design/`** — replicar no DVC com prioridade
- [ ] Validar baseline = `T14-18/` hello + `T17-06/` marloon + `more.design/` intacto + áudios únicos extraídos

Potencial de economia: ~12.8GB de 15GB (mantendo 100% do conteúdo único).

---

### Qwen
**Extractor:** ✅ entregue (24/abr)
**Reconciler:** 🔴 **PENDENTE (#46)**
**Teste incremental:** 🔴 pendente
**Status:** **AGUARDANDO RECONCILER**

Raws atuais:
- ✅ `Qwen Data/2026-04-24T17-48` (213MB) — autoritativa, com `assets/` + `projects.json`
- 🗑️ `Qwen Data/2026-04-24T16-10` (83MB), `T17-47` (19MB) — runs de teste
- ⚠️ `Qwen Data March 26` (24MB) — manual antigo

Ações:
- [ ] Construir reconciler
- [ ] Teste incremental
- [ ] Mover 2 runs de teste pra `_trash/` (~100MB)
- [ ] Decidir March 26 após reconciler

---

### DeepSeek
**Extractor:** ✅ entregue (24/abr)
**Reconciler:** 🔴 **PENDENTE (#46)**
**Teste incremental:** 🔴 pendente
**Status:** **AGUARDANDO RECONCILER**

Raws atuais:
- ✅ `DeepSeek Data/2026-04-24T16-03` (59MB) — autoritativa
- ⚠️ `DeepSeek Data Mar 27 2026` (3.1MB) — manual antigo

Ações:
- [ ] Construir reconciler
- [ ] Teste incremental
- [ ] Decidir Mar 27 antigo

---

### Perplexity
**Extractor:** ✅ entregue (24/abr)
**Reconciler:** 🔴 **PENDENTE (#46)**
**Teste incremental:** 🔴 pendente
**Status:** **AGUARDANDO RECONCILER + INCONSISTÊNCIA DE PADRÃO**

Raws atuais:
- ✅ `Perplexity Data/2026-04-24T16-13` (6.5MB) — captura nova
- ⚠️ `Perplexity Data/perplexity-full-export.json` (1MB) — JSON solto na raiz
- ⚠️ `Perplexity Data/threads-index.json` (396KB) — JSON solto na raiz

Inconsistência de padrão: Perplexity tem JSONs soltos na pasta-pai, sem pasta timestamped. Quebra o padrão das outras fontes (que têm `<Source> Data <date>/<arquivos>` ou `<Source>/<account>/<date>/`). Avaliar se esses JSONs soltos são raws antigos manuais ou se o extractor novo escreve assim.

Ações:
- [ ] Construir reconciler
- [ ] Investigar formato dos 2 JSONs soltos (antigo manual? novo extractor?)
- [ ] Decidir destino: mover pra subpasta timestamped antiga ou descartar se duplicado

---

### CLI sources (Claude Code, Codex, Gemini CLI)
**Status:** ✅ **PRONTOS** — mecanismo diferente, sem dilema de baseline

Raws CLI vivem em `data/raw/Claude Code Data/`, `Codex Data/`, `Gemini CLI Data/` — cópia incremental de `~/.claude/`, `~/.codex/`, `~/.gemini/` via `scripts/copy_cli_data.py`. Sempre incrementais por design, sem snapshot timestamped. Reproduzíveis enquanto a máquina ainda tiver os JSONLs originais.

**Não entram nesse runbook** — não tem antigos pra limpar.

---

### Manual Saves
**Status:** ✅ **PRONTOS** — formato fixo, parsers existem

`data/raw/Manual Saves/` (1.8MB): 21 clippings Obsidian + 5 copypaste + 3 terminal CC. Sem extractor (são salves manuais), sem antigos pra limpar.

---

## Sequência sugerida de execução

Ordem de fechamento por plataforma, otimizando ROI (espaço liberado vs esforço):

1. **NotebookLM** — limpa segura imediata (`_backups` + `marloon/T23-31` = 4.9GB sem nenhum delete arriscado), depois extração de áudios únicos legacy. **Maior economia.**
2. **ChatGPT** — limpa de runs de teste (340MB) + decisão sobre Mar 27 quando parser #29 rodar.
3. **Qwen** — construir reconciler (#46) → teste → limpa.
4. **DeepSeek** — construir reconciler (#46) → teste → limpa.
5. **Perplexity** — investigar JSONs soltos + construir reconciler (#46) → teste → limpa.
6. **Gemini** — construir reconciler (#46) → teste → manter antigo + novo (decisão tomada).
7. **Claude.ai** — construir reconciler (#40) → teste → limpa de T11-28 + decisão sobre exports oficiais.

Após todas as 7 fechadas: `dvc add data/raw && dvc push`. Backup completo + baseline única + ~13GB liberados.

---

## Templates úteis

### Comando de comparação por hash MD5
```bash
# Antigo vs novo
find <pasta-antiga> -type f -exec md5 -q {} \; | sort -u > /tmp/old.txt
find <pasta-nova> -type f -exec md5 -q {} \; | sort -u > /tmp/new.txt
echo "Antigos: $(wc -l < /tmp/old.txt)"
echo "Novos: $(wc -l < /tmp/new.txt)"
echo "Em ambos: $(comm -12 /tmp/old.txt /tmp/new.txt | wc -l)"
echo "Só antigo (irrecuperável se descartar): $(comm -23 /tmp/old.txt /tmp/new.txt | wc -l)"
```

### Movimento pra `_trash/`
```bash
# Antes de delete final, sempre mover pra _trash com data de movimentação
mkdir -p "data/raw/_trash/$(date +%Y-%m-%d)"
mv "data/raw/<Source> Data <data-antiga>" "data/raw/_trash/$(date +%Y-%m-%d)/"
# Validar pipeline ainda roda
pytest tests/ -v
# Após ≥1 semana sem regressão, delete final
```
