# NotebookLM — trabalho pendente pra fechar 100%

Registro de 24/abr/2026 do que ainda falta no extractor proprietário. Estado atual: 2 contas capturadas (hello 95 notebooks, marloon 48 notebooks), áudio parcial, resto descoberto mas não baixado.

## Estado atual da captura

| Conta | Notebooks | Sources | Audio Overviews baixados | Video Overview slides | Page images |
|---|---|---|---|---|---|
| hello.marlonlemes | 95 | 974 | 85 m4a (de 187 descobertos; 85 reais + 36 eram thumbnails de Video Overview + 43 sem URL no schema + 13 timeout + 10 erro) | 36 slides PNG (1º de cada) | 1344 |
| marloonlemes | 48 | 199 | 33 m4a | 5 slides PNG | 6 |

Raw em `data/raw/NotebookLM Data/{account}/{YYYY-MM-DDTHH-MM}/`.

## Gaps conhecidos (prioridade alta → baixa)

### 1. Video Overview (type=8) — baixar o vídeo real (mp4)

**Descoberta** em 24/abr/2026: type=8 não é Audio Overview, é **Video Overview** com slides. Schema:

```
ao[16] = [
    [null, 'pt-BR'],
    title,
    [
        [[slide_url, 1376, 768], alt_description, slide_text],  # slide 1
        [[slide_url, 1376, 768], alt_description, slide_text],  # slide 2
        ...
    ],
    'https://contribution.usercontent.google.com/download?c=...',  # VIDEO/AUDIO URL real
    'https://contribution.usercontent.google.com/download?c=...',  # alternativa (talvez thumbnail ou audio só)
]
```

**Bug atual:** `_extract_audio_urls` em `src/extractors/notebooklm/asset_downloader.py` pega a primeira URL via regex — que é o 1º slide (PNG), não o vídeo. Por isso 41 arquivos `.m4a` baixados eram na realidade PNGs (já renomeados pra `audio_thumb_*.png`).

**Fix necessário:**
- Detectar `ao[2] == 8` e navegar `ao[16][-2]` pra pegar URL de `contribution.usercontent.google.com/download`
- Extensão certa: `.mp4` (confirmar com HEAD request ou ffprobe pós-download)
- Baixar tambem os N slides PNG (não só o 1º)
- Capturar `alt_description` e `slide_text` de cada slide — é conteúdo rico pro estudo

**Impacto:** 41 Video Overviews (36 hello + 5 marloon) não baixados. Cada um tem ~10-30 slides com texto, plus audio/video de 20-40min.

### 2. Audios type 2/4/9 sem URL no schema

43 audios em hello que aparecem no schema mas **não têm URL** via `gArtLc`. Filter string atual:

```python
'NOT artifact.status = "ARTIFACT_STATUS_SUGGESTED"'
```

Possivelmente filtra statuses que também excluem audios ainda em geração ou já arquivados. Investigar:
- Testar sem filter
- Testar filter diferente (`status = "ARTIFACT_STATUS_READY"`)
- Testar outro rpcid — pode haver RPC separado pra audios em statuses diferentes

### 3. Audios com URL expirada (timeout ao baixar)

13 audios no hello retornam URL no `gArtLc` mas dão timeout de 300s ao baixar. Hipótese: URLs Google signed com TTL curto (1-2h). Workaround: re-fetchar RPC imediatamente antes de baixar em batch.

**Fix:** orchestrator deveria fetchar `gArtLc` + `asset_downloader` numa única sessão sem gap grande, ou re-fetchar URLs a cada 1h dentro do download.

### 4. Mind Map — só temos o UUID

`fetch_mind_map` (RPC `hPTbtc`) retorna **só o UUID** do mind map. Pra baixar a imagem:
- Investigar qual endpoint serve a imagem/SVG do mind map dado o UUID
- Pode ser `batchexecute` outro rpcid ou URL direta `notebooklm.google.com/mindmap/{uuid}/image.svg` (testar)
- Mind maps são ricos em estrutura hierárquica — provavelmente SVG com metadata ou JSON de nós

### 5. Notes / Briefs — conteúdo renderizado

`fetch_notes` (RPC `cFji9`) retorna JSON com metadata. Briefs antigos no raw tinham arquivos `{note_uuid}_brief.md` — o formato markdown vem de outro endpoint? Investigar:
- No raw antigo tem `.md` com texto; no raw novo tem só JSON
- Fetchar content do note/brief via RPC adicional ou URL direta
- Transcripts de áudio quando existirem (schema note pode ter audio_ref)

### 6. Infografias geradas (se houver)

NotebookLM em 2026 pode gerar outros artefatos além de Audio/Video Overview: infográficos, sumários visuais, flashcards. Verificar na UI novos tipos de "Generate" e mapear rpcids:
- Abrir DevTools num notebook
- Clicar em cada botão "Generate" e capturar o rpcid
- Listar tudo e incluir no `api_client.py`

### 7. ~~Source binaries originais~~ — inviável

NotebookLM **não preserva** o binário original (PDF/áudio/link/etc). Ao upload, converte tudo em texto pro RAG deles. Só arquivos text-native (.txt, .md) ficam íntegros porque já são texto. Não é limitação do extractor — é limitação da plataforma.

### 7b. Source text reconstruction (novo)

Pra sources text-native (.txt, .md, .rtf), o `hizoJc` retorna o conteúdo completo em chunks. Dá pra reconstruir o arquivo:

- Varrer chunks do `hizoJc` em ordem (`start_offset` ascendente)
- Concatenar o texto → salvar em `assets/source_texts/<notebook_uuid>/<source_uuid>_<source_name>.md`
- Pra sources PDF/áudio/link: mesma técnica dá a extração textual que o RAG usa (perde formatação, mas é o conteúdo que o Gemini viu)

Impacto: recupera o texto "original" dos inputs que o user subiu. Pra análise da interação, é o dado que importa — o user **não tem mais o binário na plataforma** mesmo.

### 8. Backfill de contas antigas

Raw antigo em `data/raw/NotebookLM Data/hello.marlonlemes/<uuid>/` tem audios + briefs + imagens baixados com script legado (bookmarklet/Playwright DOM). Nomeação por título. Lição aprendida na rodada de recovery:

- Match por título é unreliable (30% mismatch via duração cross-check)
- Alguns audios antigos são **versões anteriores** que NotebookLM regenerou depois (podcast v1 de 20min vs v2 de 2min)
- Estratégia: preservar antigos em archive separado, não tentar reconciliar com o raw novo automaticamente
- Documentado: nossos 14 mismatches removidos + 111 copiados; `assets_validated_log.json` em cada dir de raw tem detalhes

### 9. Refresh incremental

Extractor atual sempre cria novo timestamp dir e refaz tudo. Pra uso contínuo:

- Comparar UUIDs entre raw anterior e atual → fetchar só novos/mudados
- Detectar notebooks removidos no servidor e marcar como `preserved_missing`
- Similar ao reconciler do ChatGPT (`src/reconcilers/chatgpt.py`)

### 10. Reconciler

Módulo `src/reconcilers/notebooklm.py` ainda não existe. Precisa seguir o padrão `build_plan` documentado em CLAUDE.md (comparar campos `_*` semânticos, excluir operacionais tipo `_last_seen_in_server`).

### 11. Parser + pipeline integration

Parser atual (`src/parsers/notebooklm.py`) foi escrito pro schema RAW antigo. Precisa ser reescrito pro schema novo (`notebooks/*.json`, `sources/*.json`, `assets/*`). Ver #41 no backlog.

Após parser: integração no `run_pipeline.py` e merge em `data/unified/`.

## Priorização sugerida (pra quando retomar)

1. **Fix Video Overview** (#1) — 30min, captura 41 vídeos ricos em conteúdo
2. **Source binaries** (#7) — investigar endpoint, pode revelar PDFs originais
3. **Audios sem URL** (#2) — investigar filter de gArtLc
4. **Mind Map image** (#4) — rapidinho se endpoint for simples
5. **Notes/Briefs content** (#5) — revisitar endpoint
6. **Infografias novas** (#6) — DevTools probe
7. **Reconciler** (#10) — antes de parser
8. **Parser rewrite** (#11)
9. **URLs expiradas workaround** (#3) — fix no orchestrator
10. **Incremental refresh** (#9)

## Refs
- Raw atual: `data/raw/NotebookLM Data/hello.marlonlemes/2026-04-24T14-18/`, `data/raw/NotebookLM Data/marloonlemes/2026-04-24T17-06/`
- Código: `src/extractors/notebooklm/`
- RPCs documentados: MEMORY.md `project_notebooklm_rpcs_complete.md`
- Logs de validação: `assets_validated_log.json` e `assets_recovered_log.json` em cada raw dir
