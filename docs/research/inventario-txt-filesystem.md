# Inventario de .txt elegiveis no filesystem

Levantamento em 31/mar/2026. Arquivos .txt desde dez/2025 no Desktop que podem conter conversas AI salvas manualmente.

## Legenda de status

- `[ ]` — nao verificado
- `[x]` — verificado, ja integrado no pipeline (duplicata). `conv_id` aponta pro registro no unified
- `[new]` — verificado, conteudo novo, elegivel pra integracao
- `[skip]` — verificado, nao e conversa AI ou nao vale integrar

## Convenção de linkagem

- **conv_id**: `conversation_id` do parquet (chave primaria no pipeline). Preencher quando o conteudo ja esta integrado.
- **Projeto/Contexto**: descricao legivel do assunto do chat. Util pra curadoria manual e pra enriquecer `topic_id` futuro.

---

## Grupo 1 — Conversas AI por modelo (copypaste de chats)

Comparative prompting: mesmo prompt (clustering ~91k msgs WhatsApp) enviado a 4 AIs em dez/2025. Todos modificados em 2025-12-06. 3 copias identicas em 3 pastas.

| # | Status | Pasta | Arquivo | Fonte | Data ref | conv_id | Projeto/Contexto |
|---|---|---|---|---|---|---|---|
| 1 | [new] | `_backup-whatsapp-old/.../Clustering Analysis/` | CLAUDE.txt | Claude.ai | 2025-12-06 (mod); "Dezembro 2025" no texto | | WhatsApp clustering — silhouette, k-means. 1782 linhas. Dup #7, #12 |
| 2 | [new] | | GEMINI-hello.txt | Gemini (hello) | 2025-12-06 (mod) | | WhatsApp clustering — elbow/silhouette, temas. 1780 linhas. Dup #8, #13 |
| 3 | [new] | | GEMINI-marlooon.txt | Gemini (marlooon) | 2025-12-06 (mod) | | WhatsApp clustering — 3 clusters (saude, org, trabalho). 1788 linhas. Dup #9, #14 |
| 4 | [new] | | GPT.txt | ChatGPT | 2025-12-06 (mod) | | WhatsApp clustering — mais verboso (95KB). Markers "ChatGPT said:". 4274 linhas. Dup #10, #15 |
| 5 | [new] | | QWEEN.txt | Qwen | 2025-12-06 (mod) | | WhatsApp clustering — maior arquivo (118KB). Timestamp "10:10 PM". 2543 linhas. Dup #11, #16 |
| 6 | [skip] | | advanced-analysis-backup.txt | — | 2025-12-06 (mod) | | NAO e chat — backup de notebook Quarto (.qmd) com celulas Python. 1374 linhas |
| 7 | [x] | `More/.../WhatsAPP DS/` | CLAUDE.txt | Claude.ai | | | Byte-identico a #1 |
| 8 | [x] | | GEMINI-hello.txt | Gemini | | | Byte-identico a #2 |
| 9 | [x] | | GEMINI-marlooon.txt | Gemini | | | Byte-identico a #3 |
| 10 | [x] | | GPT.txt | ChatGPT | | | Byte-identico a #4 |
| 11 | [x] | | QWEEN.txt | Qwen | | | Byte-identico a #5 |
| 12 | [x] | `whatsapp-interaction-analysis/.../clustering-analysis/` | CLAUDE.txt | Claude.ai | | | Byte-identico a #1 |
| 13 | [x] | | GEMINI-hello.txt | Gemini | | | Byte-identico a #2 |
| 14 | [x] | | GEMINI-marlooon.txt | Gemini | | | Byte-identico a #3 |
| 15 | [x] | | GPT.txt | ChatGPT | | | Byte-identico a #4 |
| 16 | [x] | | QWEEN.txt | Qwen | | | Byte-identico a #5 |

> 5 arquivos unicos (#1-5). #6 nao e chat. #7-16 sao copias identicas. Episodio classico de comparative prompting (dez/2025).

## Grupo 2 — Pasted text / chats avulsos

| # | Status | Pasta | Arquivo | Fonte | Data ref | Projeto/Contexto |
|---|---|---|---|---|---|---|
| 17 | [skip] | `local-workbench/REVIEW/VOC & Club Docs Backups/` | clustering - Pasted Text.txt | — | 2026-01-29 (mod) | NAO e chat — output de notebook Quarto renderizado (cross-analysis clustering club2, 3 modelos x 3 metodos). 2662 linhas. Dup #18, #19 |
| 18 | [skip] | | Embedings - Qwen Chat Pasted Text (1).txt | — | 2026-01-29 (mod) | Byte-identico a #17 |
| 19 | [skip] | | Embedings - Qwen Chat Pasted Text.txt | — | 2026-01-29 (mod) | Byte-identico a #17 |

> Apesar dos nomes sugerirem "Qwen Chat", o conteudo e identico nos 3 e nao e conversa AI — e copypaste de notebook.

## Grupo 3 — Sessoes Claude Code exportadas

| # | Status | Pasta | Arquivo | conv_id | Projeto/Contexto |
|---|---|---|---|---|---|
| 20 | [x] | `notion-projects/` | 2026-03-08-203049-estou-fazendo-um-backup-completo-do-meu-perfil.txt | `3460817a-b425-4a88-b926-54a89c368fd2` | Backup perfil Claude Code. Subset de #21 (56 linhas a menos). 1708 linhas |
| 21 | [x] | | 2026-03-08-203722-estou-fazendo-um-backup-completo-do-meu-perfil.txt | `3460817a-b425-4a88-b926-54a89c368fd2` | Backup perfil Claude Code. Versao completa. 1764 linhas |
| 22 | [x] | | 2026-03-09-042705-implement-the-following-plan.txt | `71ed36ce-73eb-49a2-9ac1-fb4d1589eb0f` | Project Archaeologist — scaffold 296 projetos Notion→Obsidian. 4024 linhas |
| 23 | [x] | | 2026-03-09-121509-implement-the-following-plan.txt | `81c4139f-880d-48c9-8e54-e4ffc6572cab` | Archaeologist-sources — triagem automatica, inventario Drive. 2223 linhas |
| 24 | [x] | | 2026-03-10-091327-this-session-is-being-continued-from-a-previous-co.txt | `81c4139f-880d-48c9-8e54-e4ffc6572cab` | Continuacao de #23 (/resume). Snapshot parcial. 606 linhas |
| 25 | [x] | `...obsidian-mirror-notes/.../sessions/` | 2026-03-13-013439-this-session-is-being-continued-from-a-previous-co.txt | `agent-acompact-6ab3676780720e39` | Mirror Notes — debug embedded-backlinks (isDomTargetVisible). 891 linhas |
| 26 | [x] | | 20260313-sessao-otimizacao-suite-obsidian-skills.txt | `b6e667ec-6db4-4082-b79f-e840ef7a56f3` | Otimizacao suite 8 skills Obsidian. 5275 linhas |
| 27 | [x] | `...obsidian-qualia-coding/.../sessions/` | 1_2026-03-23-030810-opa-esse-projeto-ta-voando-(...).txt | `e8927986-...` | Qualia Coding — visao geral, estado, backlog. 954 linhas |
| 28 | [x] | | 2_2026-03-23-030849-le-o-plano-em-docs(...).txt | `bb49347f-...` | Qualia Coding — Fase C migracao codes→CodeApplication. 3465 linhas |
| 29 | [x] | | 3_2026-03-23-030908-fala-estou-iterando-(...).txt | `0632a07e-...` | Qualia Coding — brainstorm codebook-evolution. 6106 linhas |
| 30 | [x] | | 4_2026-03-23-030949-acabei-de-concluir-a-fase-c-(...).txt | `03517c70-...` | Qualia Coding — Fase A (hierarquia). 3356 linhas |
| 31 | [x] | | 5_2026-03-23-031036-acabei-de-concluir-a-fase-c-(...).txt | `e6e11aca-...` | Qualia Coding — export REFI-QDA (QDC+QDPX). 1948 linhas |
| 32 | [x] | | 6_2026-03-23-031133-fases-c-codes-codeapplication-(...).txt | `d0356f4e-...` | Qualia Coding — Fase B (pastas virtuais). 1324 linhas |
| 33 | [x] | | 7_2026-03-23-031153-fases-c-a-b-export-e-import-(...).txt | `230ba4d2-...` | Qualia Coding — Fase D (magnitude). 2034 linhas |
| 34 | [x] | | 8_2026-03-23-031212-fases-c-a-b-d-export-e-import-(...).txt | `7fb62323-...` | Qualia Coding — Fase E (relacoes). 1784 linhas |
| 35 | [x] | | 9_2026-03-23-031229-todas-as-fases-c-a-b-d-e-(...).txt | `fdeb72c3-...` | Qualia Coding — import REFI-QDA atualizado. 1369 linhas |
| 36 | [x] | `...obsidian-qualia-coding/.../pm/claudecode-sessions/` | 2026-03-03-000511-opa-conhea-o-projeto-do-qualia-coding.txt | `6193636c-...` | Qualia Coding — onboarding/exploracao. Turno inicial pode faltar no JSONL. Dup #41. 4559 linhas |
| 37 | [new] | | 2026-03-03-025608-command-messageproduct-managementlandscapecom.txt | — | Qualia Coding — /product-management:landscape (Sonnet 4.6 API, nao Max). JSONL nao copiado. Dup #42. 3614 linhas |
| 38 | [new] | `local-workbench/.../qualia-coding/` | 2026-02-10-ol-eu-queria-que-voc-descobrisse-para-mim-qual.txt | — | Obsidian vaults — busca plugin codemaker/CodeMirror. Dup #45. 733 linhas |
| 39 | [x] | | 2026-03-02-113203-implement-the-following-plan.txt | `7cd3c621-7f6c-4775-b5d9-5c2e99924f8a` | code-maker_v2 — implementacao hierarquia de codigo. 258 linhas |
| 40 | [x] | | 2026-03-02-113759-implement-the-following-plan.txt | `7cd3c621-7f6c-4775-b5d9-5c2e99924f8a` | Mesma sessao de #39, +20 linhas (/export). 278 linhas |
| 41 | [x] | `...qualia-coding/.../ERAS/docs-flat/` | 2026-03-03-000511-opa-conhea-o-projeto-do-qualia-coding.txt | `6193636c-...` | Byte-identico a #36 |
| 42 | [new] | | 2026-03-03-025608-command-messageproduct-managementlandscapecom.txt | — | Byte-identico a #37 |
| 43 | [x] | `local-workbench/dev/obsidian/plugins/Main/` | 2026-03-05-132524-this-session-is-being-continued-from-a-previous-co.txt | `0c388e87-369f-408b-97bf-577c60f5f0e7` | QDA porting orchestration — continuacao compactada. 3322 linhas |
| 44 | [new] | `qualia/docs/archive/claude_sources/sessions/` | 20260226 - evolucoes do qualia.txt | — | Qualia — retomada projeto antigo (observatorio-voc/DeepVoC). Pre-pipeline (02-26). 1140 linhas |
| 45 | [new] | `obsidian-plugins-workbench/` | 2026-02-10-ol-eu-queria-que-voc-descobrisse-para-mim-qual.txt | — | Obsidian vaults — busca plugin codemaker/CodeMirror. Dup #38. Pre-pipeline (02-10). 733 linhas |
| 46 | [x] | `obsidian-plugins-workbench/marlon/` | 2026-03-11-175039-implement-the-following-plan.txt | `4bab2846-018b-4a50-adbf-faa9777a81ce` | Mirror Notes — CI/CD + release workflow |

> Duplicatas confirmadas: #41=#36, #42=#37, #38=#45, #20 subset de #21, #24 snapshot de #23, #40 extensao de #39.

---

## Grupo 4 — Clippings Obsidian (extensao Chrome → vault)

Conversas AI salvas via extensao oficial do Obsidian no Chrome. Frontmatter YAML com `source` (URL do chat), `author`, `created`, tag `clippings`. Todas tem URL original — linkavel ao pipeline via conversation_id extraido da URL.

| # | Status | Pasta | Arquivo | Fonte | Data | conv_id (da URL) | Linhas | Projeto/Contexto |
|---|---|---|---|---|---|---|---|---|
| 47 | [x] | `.../claude-chats/` | 2025-05-15 - Developing a Qualitative Research Tool.md | Claude.ai | 2025-05-15 | `c915b705-95ae-4281-9d4b-d094ecd74d18` | 2824 | Qualia — ferramenta de pesquisa qualitativa. Ja no pipeline (sem titulo) |
| 48 | [new] | `.../GPT/Whatsapp Wrangler/` | 2025-11-24 - WhatsApp Wrangler Pipeline + Meta Auto-Análise Cognitiva.md | ChatGPT | 2025-11-24 | `6923806d-c490-832e-95e9-7e3a95a15143` | 13338 | WhatsApp Wrangler — pipeline + meta-analise. Fora do gap |
| 49 | [new] | `.../GPT/` | 2025-09-30 - Roteiro video ingles BairesDev.md | ChatGPT | 2025-09-30 | `68dc00c0-e194-832e-b012-fdc69fd576dc` | 31 | Roteiro video ingles BairesDev. **No gap** |
| 50 | [new] | `.../GPT/Sicredi + Mixed Methodos/` | 2025-09-26 - Case Sicredi Briefing ao Plano de Validação.md | ChatGPT | 2025-09-26 | `68d6c3fc-c6e4-832d-8435-ad92a5ef1dc2` | 502 | Case Sicredi — briefing ao plano. **No gap** |
| 51 | [new] | `.../GPT/Sicredi + Mixed Methodos/` | 2025-09-09 - Mixed Analysis Introdução para Designers.md | ChatGPT | 2025-09-09 | `68c023ab-1100-8328-a232-0de207441a83` | 49 | Mixed Methods — intro designers. **No gap** |
| 52 | [new] | `notion-projects/` | 2025-08-16 - Testes de Processo Seletivo Eduzz - Sabotadores.md | ChatGPT | 2025-08-16 | `68a0c32e-48ec-8324-a33b-b967de6f453e` | 276 | Processo seletivo Eduzz. **No gap** |
| 53 | [new] | `notion-projects/` | 2025-08-13 - Analise do meu CV.md | ChatGPT | 2025-08-13 | `689d4c88-a470-832e-9610-3c3bf94cb886` | 241 | Analise de CV. **No gap** |
| 54 | [new] | `notion-projects/` | 2025-08-12 - Projeto LGE.md | ChatGPT | 2025-08-12 | `689b4333-9464-8320-b66d-91a7d9415477` | 697 | Projeto LGE. **No gap** |
| 55 | [new] | `.../GPT/artigos e textos/` | 2025-07-23 - Obsidian descascado - Referencia para video.md | ChatGPT | 2025-07-23 | `68815472-5e94-800c-bdc6-fa9b7a38ca9d` | 113 | Obsidian — ref para video. **No gap** |
| 56 | [new] | `notion-projects/` | 2025-07-22 - Projeto SSB Consultoria Shopping.md | ChatGPT | 2025-07-22 | `68800312-d8f0-800c-9aad-028ef53d9824` | 406 | SSB Consultoria Shopping. **No gap** |
| 57 | [new] | `.../GPT/.../Linguagens de Marcação/` | 2025-07-22 - Pesquisa Profunda - Linguagens de Marcação.md | ChatGPT | 2025-07-22 | `687ff085-9e5c-800c-b9be-2b2733425346` | 475 | Linguagens de marcacao. **No gap** |
| 58 | [new] | `.../GPT/.../Linguagens de Marcação/` | 2025-07-22 - Genealogia Linguagens de Marcação e Serialização.md | ChatGPT | 2025-07-22 | `687feee9-0118-800c-928a-4a993263173f` | 211 | Genealogia linguagens. **No gap** |
| 59 | [new] | `notion-projects/` | 2025-07-13 - HP Job Previewer.md | ChatGPT | 2025-07-13 | `6873dc6e-553c-800c-84bb-cd611ed34787` | 129 | HP Job Previewer. **No gap** |
| 60 | [new] | `.../GPT/artigos e textos/` | 2025-07-13 - Historia Semiotica e Filosofia.md | ChatGPT | 2025-07-13 | `68733889-12a4-800c-bc4e-e8d499338b7e` | 74 | Historia semiotica. **No gap** |
| 61 | [new] | `.../GPT/Design Ethics + Dialeticas/` | 2025-07-09 - Dialetica de Mentes Projetadas - Post LinkedIn.md | ChatGPT | 2025-07-09 | `686edd5c-f47c-800c-8ca9-bb180ff6e3c4` | 41 | Dialetica mentes projetadas — LinkedIn. **No gap** |
| 62 | [new] | `.../GPT/Sicredi + Mixed Methodos/` | 2025-07-05 - Consolidação Case Sicredi e Reflexão Epistemológica.md | ChatGPT | 2025-07-05 | `6868deac-ea9c-800c-84e3-caaec0c3c7a9` | 607 | Case Sicredi — reflexao epistemologica. **No gap** |
| 63 | [new] | `.../GPT/Design Ethics + Dialeticas/` | 2025-07-09 - Dialetica de Mentes Projetadas - Conceito Inicial.md | ChatGPT | 2025-07-09 | `686eb82c-7508-800c-a8a2-6da33d98c296` | 163 | Dialetica mentes projetadas — conceito. **No gap** |
| 64 | [new] | `notion-projects/` | Apelido Marlonauta - GPT.md | ChatGPT | 2025-07-09 | `686ea7ca-07fc-800c-b49d-e9c27a8ba4c0` | 23 | Apelido Marlonauta. **No gap** |
| 65 | [new] | `.../GPT/Design Ethics + Dialeticas/` | 2025-07-09 - Etica no design - Discussão.md | ChatGPT | 2025-07-09 | `686e95f9-bc4c-800c-b1cf-502a56efd481` | 316 | Etica no design. **No gap** |
| 66 | [new] | `.../GPT/artigos e textos/` | 2025-07-09 - Airbnb.md | ChatGPT | 2025-07-09 | `686de281-d638-800c-97fc-77d0641966ec` | 64 | Airbnb. **No gap** |
| 67 | [new] | `.../GPT/Design Ethics + Dialeticas/` | 2025-07-09 - Deapers of Parakeets Explicado - Victor Papenek.md | ChatGPT | 2025-05-09 | `686decaf-9a2c-800c-b7e8-322f2e37436b` | 37 | Victor Papanek. Fora do gap |

> 21 clippings: 1 Claude.ai ja integrado (#47) + 20 ChatGPT novos (#48-67).
> **18 dos 20 ChatGPT caem no gap jul-set/2025** (periodo sem cobertura do export Chrome).
> #48 (nov/2025) e #67 (mai/2025) estao fora do gap mas tambem nao estao no pipeline.

---

## Descartados (nao sao conversas AI)

- `notion-projects/.archaeologist/` — batches de processamento do Archaeologist (dados intermediarios)
- `notion-projects/projects/` — fichas Archaeologist (2007, 2023) com tag clippings no frontmatter mas nao sao chats
- `notion-projects/xMOSx Vault Overview Report.md` — relatorio de vault, nao e chat
- `whatsapp-interaction-analysis/data/` — raw data WhatsApp, corpus processado
- `_backup-whatsapp-old/.../data/` — idem
- `local-workbench/.../reddit/` — scrapes de Reddit pra market-intel Qualia
- `local-workbench/.../yt-nblm-skill/` — transcripts de YouTube
- `observatorio-voc/` — dados Qualtrics, requirements
- Todos os `egg-info/`, `dependency_links.txt`, `SOURCES.txt`

## Proximos passos

- [ ] Verificar duplicatas entre pastas (grupos 1 e 3)
- [ ] Decidir quais integrar no pipeline
