# Migration notes pro filho — buffer 2026-05-04

Conteúdo recuperado durante o cleanup pós-migração do projeto análise. **Nada aqui mora aqui por mérito** — é tudo material que foi removido do análise mas pode valer pro irmão (`~/Desktop/multi-ai-session-data-extractor/`) consumir quando você quiser.

## O que tem

### Docs de captura (recuperados do git history)

Originalmente em `docs/research/`. Deletados nos commits e913df2, e622580. Recuperados via `git show` em 2026-05-04.

| Arquivo | Linhas | Conteúdo |
|---|---|---|
| `diario-export-chatgpt.md` | 162 | Diário do trabalho de export ChatGPT (Bearer token, Cloudflare, More dropdown) |
| `gemini-export-setup.md` | 139 | Setup login + 2 contas Gemini |
| `notebooklm-setup.md` | 109 | Setup login + 3 contas NotebookLM |
| `notebooklm-download-poc.md` | 179 | POC de download de outputs gerativos |
| `notebooklm-pending-work.md` | 84 | Trabalho pendente do download (pode estar resolvido pelo `project_notebooklm_complete`) |
| `notebooklm-inventario.md` | 96 | Inventário de notebooks (geral) |
| `notebooklm-inventario-marloonlemes.md` | 54 | Inventário conta marloonlemes |
| `notebooklm-inventario-more-design.md` | 17 | Inventário conta more.design |
| `perplexity-setup.md` | 73 | Setup Perplexity |
| `pipeline-overview.md` | 305 | Overview do pipeline antigo (raw → unified) — pode complementar `operations.md` |

### Findings de captura (recuperados de memory)

Originalmente em memories de Claude Code do projeto análise. Conteúdo da categoria A (findings de discovery/API que valem pro filho). Consolidado em:

- **`EXTRACTOR-FINDINGS-from-memory.md`** (949 linhas) — 11 findings:
  - ChatGPT: shared_id_bug, voice_transcript estrutura, assets_endpoint, project_sources endpoint
  - Claude.ai: export filtra/API não filtra, endpoints, estrutura raw
  - Gemini: decisão API (batchexecute) vs DOM, rpcids
  - NotebookLM: mapa completo de rpcids, 9 outputs gerativos, bug Video Overview type=8
  - Reconcilers: padrão build_plan (comparar enrichment local + timestamp)
  - Claude Code: pendência de imagens base64 inline

## Como levar pro filho

Sugestão (não fiz porque o filho está com trabalho pendente em CLAUDE.md/dashboard/README):

1. Criar `docs/research/` no filho (não existe ainda)
2. Mover os docs de captura recuperados pra lá (cada um vira um arquivo)
3. Pegar `EXTRACTOR-FINDINGS-from-memory.md` e desmembrar em `docs/research/findings/<source>.md` por plataforma, ou manter consolidado como `docs/research/extractor-findings.md`

Ou: deixar o buffer como está e consultar quando precisar — está tudo num lugar só, indexado.

## O que NÃO foi recuperado

- `docs/github-issue-gpt2claude.md` — issue feita pra projeto de terceiros (GPT2Claude Migration Kit). Filho não usa essa ferramenta — captura via API direta. Sem valor pro filho. **Disponível no git history daqui** (commit `f61a5b3`) caso precise.
- Todo o código deletado (`src/extractors/`, `src/parsers/`, `src/reconcilers/`, scripts de captura): **não recuperado** porque está no filho como versão canônica, e no git history daqui (tag `pre-cleanup` em commit `9e47044`).
