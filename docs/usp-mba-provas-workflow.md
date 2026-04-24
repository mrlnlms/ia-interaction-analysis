# USP/ESALQ MBA — Workflow de provas com Claude.ai

Documenta o pipeline que processa chats Claude.ai do curso de MBA em Data Science & Analytics (USP/ESALQ, Wilson Tarantin Jr. + Luiz Paulo Fávero) em arquivos markdown de prova distribuídos no vault do curso.

## Contexto

O Marlon cursa o MBA desde out/2025 e usa o Claude.ai como ferramenta de apoio pra muitas das avaliações da plataforma USP. Esses chats são capturados pela base unified deste projeto (`data/unified/`) e ficam disponíveis como qualquer outra conversa claude_ai.

A partir de 24/abr/2026 foi criado um pipeline pra:

1. **Detectar** chats de prova na base unified via heurística robusta
2. **Extrair** as 10 questões oficiais + resposta marcada pelo Claude + racional
3. **Gerar** um `.md` por avaliação USP oficial (não por chat — 1 chat pode cobrir 2 provas e vice-versa)
4. **Distribuir** os `.md`s dentro do vault do curso, na pasta `tests/` de cada aula

O vault vive **fora deste repo** (`/Users/mosx/Desktop/Data Science & Analytics/`) — é um vault Obsidian com sua própria estrutura e seu próprio `CLAUDE.md`. Este projeto é só a infra de captura + script de processamento.

## Script

**Path:** `scripts/generate_usp_provas_md.py`

**Dependências:**
- Raw do Claude.ai extractor em `data/raw/Claude Data <timestamp>/` (conversations/ + assets/)
- Python 3 stdlib apenas (`json`, `re`, `shutil`, `pathlib`) — sem `duckdb`, sem `pandas`

**Como rodar:**

```bash
cd "/Users/mosx/Desktop/AI Interaction Analysis"
python3 scripts/generate_usp_provas_md.py
```

Saída: mds escritos em `<aula>/tests/` de cada aula correspondente no vault externo + imagens `.webp` em `<aula>/tests/attachments/`.

## Estrutura interna do script

Duas listas de configuração:

### `PREMIUM_PROVAS` — mds com texto oficial USP

Usado quando você tem o gabarito completo da plataforma USP. Cada entrada:

```python
{
    "filename": "2025-11-19-clustering-i.md",
    "dest_pasta": "03 - Unsupervised .../01 - Clustering/2025-11-11 ... Clustering I",
    "nome": "Avaliação de Unsupervised Machine Learning: Clustering I",
    "realizada": "19/11/2025 às 09h46",
    "nota": "10/10",
    "tentativa": "1 de 3",
    "chat_ref": {"conv_id": "...", "titulo": "..."},
    "questoes": [
        {"n": 1, "enunciado": "...", "resposta": "...", "chat_needle": "keyword"},
        ...
    ],
}
```

- `chat_needle` é um trecho textual único da Q pra achar a discussão no chat (opcional — `None` = Q não discutida no chat)
- Quando `chat_needle` existe e acha match, a discussão vira callout `> [!quote]` no md
- Conhecer o gabarito permite marcar `**Resposta correta:**` corretamente, sem depender do que o Claude respondeu

### `CHAT_PROVAS` — mds baseados só no chat

Usado quando não tem o gabarito oficial (ou foi tirado direto do chat). Cada entrada:

```python
{
    "filename": "2026-03-19-regressao-iii.md",
    "dest_pasta": "04 - Supervised .../01 - Regressão/2026-02-24 ... III",
    "nome": "Avaliação de Supervised Machine Learning: ...",
    "realizada": "19/03/2026",
    "nota": "9/10",
    "conv": "be6055d3-...",
    "chat_title": "Respostas de estatística",
    "seq_start": 0, "seq_end": 26,
}
```

- `seq_start`/`seq_end` é a faixa de msgs do JSON (0-indexed) que cobre essa prova
- Heurística de chunk separa Q↔resposta automaticamente
- Quando `nota < 10`, o md recebe callout `> [!warning]` alertando que 1+ Q diverge do gabarito real

## Heurística pra descobrir prova nova na base

Chats de prova são detectáveis por `count("assinale") >= 3` por conversation_id. Essa heurística captura inclusive chats híbridos (que começam como dúvida conceitual e viram prova sem marcador).

```python
from src.db import DuckDBManager
db = DuckDBManager('data/unified')
q = '''
SELECT c.conversation_id, c.title, c.created_at, c.message_count
FROM conversations c JOIN messages m USING(conversation_id)
WHERE c.source='claude_ai' AND c.created_at > '<última-prova-processada>'
GROUP BY c.conversation_id, c.title, c.created_at, c.message_count
HAVING SUM(LOWER(COALESCE(m.content,'')) LIKE '%assinale%') >= 3
ORDER BY c.created_at
'''
db.conn.execute(q).fetchdf()
```

**Cuidado com falso positivo:** a heurística é sensível. Ler o conteúdo antes de processar. Chats fora do curso podem ter o padrão (ex: alguém testando múltipla escolha de outro assunto).

## Adicionando prova nova

1. **Verifica se o chat caiu na captura:** rodar a query acima, confirmar que `conversation_id` novo aparece.
2. **Decide se é PREMIUM ou CHAT_BASED:**
   - PREMIUM: você tem acesso ao gabarito oficial da plataforma USP (Q's completas + respostas corretas)
   - CHAT_BASED: só tem o chat (suficiente quando nota é 10/10 — resposta do Claude = gabarito)
3. **Adiciona entrada em `PREMIUM_PROVAS` ou `CHAT_PROVAS`** em `scripts/generate_usp_provas_md.py`.
4. **Roda o script** — sobrescreve os mds existentes + gera o novo no destino correto.
5. **No vault, atualiza `tests.md` da aula:** mudar status de `pendente` pra `feita`, adicionar nota, chat, data.

## Estado atual (24/abr/2026)

**Processados:** 15 mds (3 PREMIUM + 12 CHAT_BASED) cobrindo 15 das 17 avaliações realizadas no curso.

**Status das 17 avaliações:**
- 10 com nota 10, 4 com nota 9 = 14 feitas + 1 unificada (Fundamentos + Python combinada, nota 10)
- 2 zeradas (ACSM I 13/01 e Logística II 17/03) — sem md, perdidas sem acesso ao gabarito
- 1 pendente (Multinível II 14/04)

**Chats Claude.ai que cobrem as provas:**

| conv_id | Chats de prova |
|---|---|
| `889185f8-...` | Fund+Python (Q1-5) + Clustering I (Q6-11) |
| `2c8b8fee-...` | Clustering II + PCA I + PCA II |
| `ee1df088-...` | ACSM II + Regressão I |
| `9028427f-...` | Exercícios Aplicados + Regressão II |
| `be6055d3-...` | Regressão III + IV + Logística Binária I |
| `d6e83af7-...` | Contagem I + Multinível I + Contagem II |

Tags dessa categoria no registry de chats classificados: `prova`, `usp-mba-ds`, `prof-wilson-tarantin`, + tags de conteúdo específico (clustering, pca, regressão, etc).

## Relação com o vault externo

- **Doc de linkagem prova↔aula:** `/Users/mosx/Desktop/Data Science & Analytics/classes/curso-ds-stats-provas-linkagem.md` (fora deste repo, dentro do vault)
- **CLAUDE.md do vault** (`/Users/mosx/Desktop/Data Science & Analytics/CLAUDE.md`) tem seção "Fluxo de processamento de prova" apontando pra este script
- **Memory do vault** (`project_provas_workflow.md`) tem pointer pro script + resumo de uso

O script escreve em paths hardcoded do vault externo. Se o vault for movido, atualizar a constante `CLASSES` no topo do script.

## Diferenciação entre as camadas no `<aula>/tests/`

| Arquivo | Fonte | Propósito |
|---|---|---|
| `tests.md` | Vault (folder note) | Frontmatter com status, nota, links. 1ª linha das Q's. **Oficial do vault.** |
| `YYYY-MM-DD-<tema>.md` | Este script | 10 Q's completas com alternativas + resposta + quote do chat |
| `screenshots/*.png` | Vault (captura manual) | Capturas oficiais da plataforma USP |
| `attachments/*.webp` | Este script | Previews das imagens coladas no chat Claude.ai |
| `avaliacao-docente/*.png` | Vault (captura manual) | Pesquisas de feedback sobre aulas (não provas) |

## Pendente

- **Multinível II** (14/04) — prova pendente. Quando o Marlon fizer e a captura rodar, adicionar em `CHAT_PROVAS` ou `PREMIUM_PROVAS`.
- **Fusão opcional** `tests.md` ↔ md processado — hoje as duas camadas convivem. Unificar é trabalho futuro (nice-to-have).
- **Respostas incorretas em provas com nota 9** — 4 provas (Exercícios Aplicados, Regressão II/III/IV, Contagem II, Multinível I) têm 1 Q onde o Claude divergiu do gabarito. Se trouxer o texto oficial, promover pra PREMIUM e o callout `> [!warning]` sai.
