# DVC Runbook — Backup e versionamento de dados no Google Drive

Guia operacional do DVC (Data Version Control) configurado no projeto. Se algo der errado ou precisar restaurar dados, vem aqui primeiro.

## O que o DVC faz aqui

- Versiona pastas grandes (`data/curated/`, `data/processed/`, `data/unified/`) como "git pra dados".
- Arquivos reais ficam no Google Drive (pasta `ai-interaction-dvc`).
- No git ficam só os ponteiros `.dvc` (arquivos pequenos com hash MD5).
- Cada commit do git captura o estado dos dados naquele momento — `git checkout` + `dvc checkout` volta no tempo.
- Modo **content-addressed**: nunca sobrescreve, nunca apaga. Deleções no local nao propagam pro Drive.

## Estado atual (atualizado 2026-05-04 — pos-migracao pra consumer)

| Pasta | Tamanho | Status DVC |
|---|---|---|
| `data/curated/` | 1.2MB | [x] tracked + pushed (trabalho deste projeto) |
| `data/processed/` | ~172MB | [x] **import DVC** do filho (read-only) |
| `data/unified/` | ~171MB | [x] **import DVC** do filho (read-only) |
| `data/raw/` | — | nao mora aqui (canonico no filho) |
| `data/merged/` | — | nao mora aqui (canonico no filho) |

**Mudanca de modelo (2026-05-04):** `processed/` e `unified/` deixaram de
ser tracked por `dvc add` aqui — agora sao **imports** do filho
(`~/Desktop/multi-ai-session-data-extractor/`) que eh a casa canonica
completa do pipeline (raw → unified). Atualizar com:

```bash
.venv/bin/dvc update data/processed.dvc data/unified.dvc
```

Filho versiona `raw/` + `merged/` + `external/` + canonicos como cofre
completo no mesmo gdrive. Pai consome so o que eh derivado canonico
(`processed/` + `unified/`).

## Credenciais

- **Remote:** Google Drive, pasta `ai-interaction-dvc` (ID: `101HMnOKvRYPZ6qQQu9iqCDcyWr_qx8fo`)
- **Autenticacao:** OAuth Client proprio em `console.cloud.google.com` (projeto `ai-interaction-dvc`)
- **Client ID:** no `.dvc/config` (commitado no git — nao e secreto)
- **Client Secret:** no `.dvc/config.local` (gitignored — nao e commitado)
- **Token cacheado em:** `~/Library/Caches/pydrive2fs/` (renovavel automaticamente)

Se o token expirar (raro, ~6 meses), DVC abre browser pra reautenticar.

## Comandos do dia-a-dia

### Depois de alterar dados (manual — ate os hooks estarem plugados)

```bash
cd ~/Desktop/"AI Interaction Analysis"
source .venv/bin/activate

# Captura mudancas (rapido, hashing)
dvc add data/curated data/processed data/unified

# Ver o que mudou
git status

# Commit dos ponteiros
git add data/*.dvc
~/.claude/scripts/commit.sh "data: snapshot ingestao <descricao>"

# Upload dos deltas pro Drive
dvc push
```

### Conferir o que esta sincronizado

```bash
# Lista o que seria pushed (nada = tudo sincronizado)
dvc push --dry

# Lista o que falta baixar (se voce clonou o repo em outra maquina)
dvc pull --dry

# Estado geral
dvc status
dvc status --cloud   # compara com o remote
```

### Voltar no tempo

```bash
# Quero ver como o curated estava no commit X
git log -- data/curated.dvc       # lista commits que mexeram em curated
git checkout <commit-hash>        # volta o ponteiro
dvc checkout                      # DVC monta data/curated daquele commit
```

Pra voltar ao presente:
```bash
git checkout main
dvc checkout
```

### Garbage collection (limpar versoes antigas)

Conforme o tempo passa, o cache local e o remote acumulam versoes antigas dos parquets derivados (`processed/`, `unified/`). Pode ficar pesado.

**CUIDADO:** `dvc gc` apaga blobs que nao sao referenciados pelos ponteiros atuais. Se voce quer preservar a historia completa, nao rode `gc`.

```bash
# Ver o que seria apagado, sem apagar
dvc gc --cloud --all-branches --dry-run

# Apagar de verdade (so cache local)
dvc gc --workspace

# Apagar no remote tambem (cuidadooooo)
dvc gc --cloud --all-branches
```

Recomendacao: rodar `dvc gc --workspace` trimestralmente no cache local. No remote, so rodar se a conta do Drive estiver estourando.

## Situacoes problematicas

### "Meu Mac morreu, preciso restaurar tudo"

Novo Mac:
```bash
# 1. Clonar o repo
git clone <repo-url>
cd ai-interaction-analysis
python3 -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
pip install 'dvc[gdrive]'

# 2. Copiar o .dvc/config.local do backup (tem o client_secret)
# Se nao tem backup do config.local, cria de novo:
dvc remote modify --local gdrive_remote gdrive_client_secret <SECRET>

# 3. Baixar dados
dvc pull
# Na primeira vez abre browser pra OAuth — mesma conta gmail, mesmo OAuth client
```

### "Apaguei data/ local sem querer"

```bash
dvc checkout   # restaura tudo a partir do cache local
# ou, se cache local tambem foi embora:
dvc pull       # baixa do Drive
```

### "dvc push falhou com erro 403"

1. Verifica se o token expirou: `rm -rf ~/Library/Caches/pydrive2fs/` e `dvc push` de novo (forca reautenticacao)
2. Verifica se o email ainda esta na test users list: https://console.cloud.google.com/auth/audience?project=ai-interaction-dvc
3. Verifica se a pasta `ai-interaction-dvc` no Drive ainda existe e nao mudou de owner

### "Quero trocar de Google Account"

```bash
# Desautoriza o OAuth client no Google da conta antiga
# https://myaccount.google.com/permissions

# Limpa o cache do DVC
rm -rf ~/Library/Caches/pydrive2fs/

# Proximo dvc push vai pedir OAuth de novo — login com a nova conta
dvc push
```

### "O OAuth continua dando 'app is blocked'"

Provavelmente o email nao esta na test users list. Adiciona em:
https://console.cloud.google.com/auth/audience?project=ai-interaction-dvc

## Arquivos importantes (e o que NAO commitar)

| Arquivo | Vai pro git? | Por que |
|---|---|---|
| `.dvc/config` | SIM | Config compartilhada — URL do remote, client_id |
| `.dvc/config.local` | NAO (gitignored) | Contem `gdrive_client_secret` |
| `.dvc/cache/` | NAO (gitignored) | Cache local dos blobs |
| `.dvcignore` | SIM | Padroes que DVC ignora |
| `data/*.dvc` | SIM | Ponteiros (hash + size + paths) |
| `data/.gitignore` | SIM | Gera pelo DVC, diz pro git ignorar as pastas trackadas |
| `data/curated/`, `data/processed/`, `data/unified/` | NAO (gitignored via DVC) | Conteudo real |

## Recuperacao de credenciais

Se perder o Client Secret:
1. https://console.cloud.google.com/auth/clients?project=ai-interaction-dvc
2. Clica no `ai-interaction-dvc-desktop`
3. **Reset Secret** ou cria um novo client (Client ID muda tambem)
4. Atualiza `.dvc/config` e `.dvc/config.local`

Se perder acesso ao projeto Google Cloud inteiro: cria um novo projeto, nova Auth Platform, novo OAuth client, e reconfigura. Os dados no Drive continuam la — so precisa apontar de novo.

## Quando NAO usar DVC

- Anotacoes temporarias que voce nao quer versionar → `local/` (ja gitignored)
- Dados de saida de notebooks (HTML renderizado) → fica fora de `data/`
- Logs → idem

## Referencias rapidas

- Docs oficiais: https://dvc.org/doc
- Setup original documentado no CLAUDE.md
- Backlog item #1 (parcial) + #28 (raw pendente)
- Projeto Google Cloud: `ai-interaction-dvc`
- Pasta Drive: https://drive.google.com/drive/folders/101HMnOKvRYPZ6qQQu9iqCDcyWr_qx8fo
