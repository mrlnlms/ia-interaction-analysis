# NotebookLM — estado da captura

Atualizado 24/abr/2026 22:30. **Captura proprietária 100% mapeada e funcional.**

## Estado atual da captura

| Conta | Notebooks | Audios | Videos | Slide Decks | Text Artifacts | Notes | Mind Maps | Source Pages |
|---|---|---|---|---|---|---|---|---|
| hello.marlonlemes | 95 | 85 | 12 | 32 (16 decks) | 62 | 77 | 51 | 1.344 |
| marloonlemes | 48 | 34 | 4 | 4 (2 decks) | 21 | 96 | 53 | 0 |
| **TOTAL** | **143** | **119** | **16** | **36** | **83** | **173** | **104** | **1.344** |

Total: **1.874 arquivos**. 0 erros nas últimas rodadas.

Raw em `data/raw/NotebookLM Data/{account}/{YYYY-MM-DDTHH-MM}/`.
Backup em `data/raw/_backups/NotebookLM-2026-04-24/` (3.9GB).

## Os 9 tipos de outputs do NotebookLM

Mapeados via probe headful + análise do gArtLc. Cada tipo tem seu rpcid/handling:

| Tipo na UI | gArtLc type | Formato | Como capturamos |
|---|---|---|---|
| Audio Overview | 1 | m4a | URL lh3 em `ao[6][2]`, download direto |
| Blog Post / Report | 2 | texto JSON | fetch via `v9rmvd` por UUID |
| Video Overview | 3 | mp4 | URL lh3 em `ao[8][1]`, download direto |
| Flashcards | 4 | JSON | fetch via `v9rmvd` |
| Quiz | 4 | JSON | fetch via `v9rmvd` |
| Data Table | 7 | JSON | fetch via `v9rmvd` |
| Slide Deck | 8 | PDF + PPTX | URLs `contribution.usercontent.google.com` em `ao[16][-2]` (PDF) e `ao[16][-1]` (PPTX) |
| Infographic | 9 | JSON | fetch via `v9rmvd` |
| Mind Map | (não vai por gArtLc) | árvore JSON inline | vem dentro do `cFji9` (notes) como string JSON com `{"name", "children":[...]}` |

Notes/Briefs também vêm no mesmo `cFji9`, separados de Mind Maps por heurística (mind map começa com `{`).

## Infraestrutura entregue

- **Extractor proprietário** completo: `src/extractors/notebooklm/`
  - `auth.py` — Playwright persistent_context com profile-per-account, channel="chrome"
  - `batchexecute.py` — call_rpc helper, parse de envelope `)]}'` + length-prefix + wrb.fr
  - `api_client.py` — métodos semânticos pra todos rpcids (wXbhsf, rLM1Ne, VfAZjd, khqZz, cFji9, gArtLc/fetch_artifact, hizoJc, v9rmvd, CYK0Xb, hPTbtc)
  - `discovery.py` — lista notebooks com timestamps (update_time, create_time)
  - `fetcher.py` — per-notebook fetch paralelo
  - `asset_downloader.py` — extração + download dos 9 tipos + offline save de notes/mind maps
  - `orchestrator.py` — run_export end-to-end
- **Reconciler** (`src/reconcilers/notebooklm.py`) padrão `build_plan` com `FEATURES_VERSION` (atualmente v2). Bumpa quando rpcid novo é adicionado, força refetch.
- **Scripts**:
  - `notebooklm-login.py` — login persistente
  - `notebooklm-export.py` — captura completa
  - `notebooklm-download-assets.py` — baixa assets do raw com `--copy-from-prev` automático (evita re-download massivo)
  - `notebooklm-reconcile.py` — merge incremental com previous merged
  - `notebooklm-probe-*.py` — scripts de probe (DevTools sem clicar) usados na descoberta dos rpcids

## O que NÃO é viável (limitação da plataforma, não do extractor)

- **Source binaries originais** — NotebookLM converte tudo em texto pro RAG; binários PDF/áudio/link uploadados não são preservados pelo servidor. Texto extraído (chunks via `hizoJc`) já capturamos.

## Incremental funcionando (atualizado 2026-04-25)

Orchestrator agora usa **lite-fetch** (3 RPCs por notebook em paralelo) pra detectar mudança semântica antes do full fetch (6 RPCs):

- 1ª capture (full, sem raw anterior): ~8min pros 95 notebooks
- 2ª capture (re-run, lite-fetch decide): ~2min — pula full fetch dos unchanged
- `--notebook UUID`: skip lite-fetch, fetcha só esse 1 (~46s)
- `--full`: força full fetch de tudo

**Limitação conhecida**: abrir um notebook na UI bumpa `update_time` mesmo sem mudança real → cai em full fetch (falso positivo). Conteúdo é o mesmo então merged não estraga, só desperdiça fetch.

## Pendências reais — ainda abertas

| # | Item | Esforço | Impacto |
|---|---|---|---|
| 1 | **Parser novo** pra consumir raw novo no pipeline `data/unified/` (substitui parser legacy) | 2-3d | Alto — destrava análise dos artifacts no DuckDB |
| 2 | **Pipeline integration** — usar raw novo como fonte autoritativa em `run_pipeline.py` | 1d | Alto — dependência do #1 |
| 3 | Audios "órfãos" (12 hello, 0 marloon) — preservados no disco, sumiram do schema atual do servidor (foram regenerados/substituídos) | 0 (já preservados) | Marginal — `assets_orphans_log.json` no raw documenta |
| 4 | URLs `contribution.usercontent` têm TTL — testar refetch incremental funciona após dias | 0 trabalho, só observar | Operacional — reconciler bumpa via FEATURES_VERSION se URL morrer |
| 5 | Refinar lite-fetch lenient pra eliminar falsos positivos por UI access (atualmente notebooks acessados na UI caem em full fetch desnecessário) | Medio (1-2h) | Baixo — fetch desnecessário mas correto |

## Refs
- Raw atual hello: `data/raw/NotebookLM Data/hello.marlonlemes/2026-04-24T22-21/`
- Raw atual marloon: `data/raw/NotebookLM Data/marloonlemes/2026-04-24T17-06/`
- Backup: `data/raw/_backups/NotebookLM-2026-04-24/`
- Merged: `data/merged/NotebookLM/{account}/{YYYY-MM-DD}/`
- Memory: `project_notebooklm_rpcs_complete.md`, `project_notebooklm_video_overview.md`, `project_notebooklm_old_mismatch.md`
