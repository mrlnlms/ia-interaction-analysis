# Manual de setup — DVC + Google Drive

Guia passo-a-passo do que fizemos pra configurar backup automatico de dados no Google Drive via DVC. Use este doc se precisar montar o mesmo esquema em outra maquina, outro projeto, ou refazer do zero.

**Para operacao dia-a-dia (depois do setup pronto), veja `docs/dvc-runbook.md`.**

## O que e e o que resolve

**Problema:** `data/` e gitignored (30GB+, pessoal, nao vai pro GitHub). Se o Mac pifar ou alguem der `rm` errado, horas de classificacao humana vao embora.

**Solucao:** DVC (Data Version Control) trata dados como git trata codigo — cada `dvc push` sobe deltas pro Google Drive. Nunca apaga versoes antigas, da pra voltar no tempo via `git checkout` + `dvc checkout`.

**Modelo:** git versiona ponteiros `.dvc` (pequenos, 100 bytes). DVC versiona os bytes reais no Drive, organizados por hash (content-addressed).

## Pre-requisitos

- Conta Google (gmail qualquer)
- Google Drive com espaco disponivel (Google One ou plano free de 15GB — depende do tamanho dos dados)
- Python 3.9+ com venv ativo no projeto
- Git inicializado no projeto

## Parte 1 — Google Cloud (10 min)

### 1.1 Criar projeto

1. https://console.cloud.google.com/
2. Dropdown de projetos no topo → **New Project**
3. Nome: `ai-interaction-dvc` (ou o que fizer sentido)
4. "No organization" → **Create**

### 1.2 Habilitar Drive API

1. Menu (☰) → **APIs & Services** → **Library**
2. Busca "Google Drive API" → clica
3. **Enable**

### 1.3 Configurar Google Auth Platform (consent screen)

1. https://console.cloud.google.com/auth/overview?project=SEU_PROJETO
2. **Get started** → preenche:
   - App name: `ai-interaction-dvc`
   - Support email: teu gmail
3. **Audience**: `External`
4. Contact info: teu gmail
5. Aceita termos → **Create**

### 1.4 Adicionar test user (CRITICO — senao da Access Denied)

1. Menu lateral → **Audience**
2. Role ate **Test users**
3. **+ Add users** → cola teu gmail
4. **Save**

### 1.5 Criar OAuth Desktop Client

1. Menu lateral → **Clients**
2. **+ Create client**
3. Application type: `Desktop app`
4. Name: `ai-interaction-dvc-desktop`
5. **Create**
6. Modal mostra **Client ID** e **Client Secret** — copia os dois **antes de fechar**. Se fechar sem copiar, tem que resetar o secret depois.

### 1.6 Criar pasta no Drive

1. Drive → **Meu Drive** → nova pasta (ex: `ai-interaction-dvc`)
2. Entra nela e copia a URL da barra (o ID e o que vem depois de `/folders/`)

## Parte 2 — DVC local (5 min)

### 2.1 Instalar DVC

```bash
cd /caminho/do/projeto
source .venv/bin/activate
pip install 'dvc[gdrive]'
```

### 2.2 Inicializar DVC no repo

```bash
dvc init
```

Cria `.dvc/config`, `.dvc/.gitignore`, `.dvcignore`. Esses 3 arquivos vao pro git no proximo commit.

### 2.3 Configurar remote

```bash
dvc remote add -d gdrive_remote gdrive://ID_DA_PASTA_AQUI
dvc remote modify gdrive_remote gdrive_client_id 'SEU_CLIENT_ID'
dvc remote modify --local gdrive_remote gdrive_client_secret 'SEU_CLIENT_SECRET'
```

- `gdrive_client_id` vai em `.dvc/config` (compartilhado no git — nao e secreto)
- `gdrive_client_secret` vai em `.dvc/config.local` (gitignored por padrao — nao vai pro git)

### 2.4 Commit do setup

```bash
git add .dvc/ .dvcignore
git commit -m "chore(dvc): init DVC + configura Google Drive"
```

## Parte 3 — Primeiro uso (10 min + tempo de upload)

### 3.1 Trackar as pastas de dados

```bash
dvc add data/curated data/processed data/unified
```

Cria `data/curated.dvc`, `data/processed.dvc`, `data/unified.dvc` + `data/.gitignore`.

### 3.2 Commitar os ponteiros

```bash
git add data/*.dvc data/.gitignore
git commit -m "chore(dvc): track pastas de dados"
```

### 3.3 Primeiro push (OAuth + upload)

```bash
dvc push
```

**Primeira vez:**
1. Um URL aparece no terminal
2. Browser abre automaticamente
3. Escolhe a conta do gmail que voce adicionou como test user
4. Tela "Google hasn't verified this app" → **Advanced** → **Go to APP_NAME (unsafe)**
   - "unsafe" e jargao do Google pra "app nao pagou verificacao". E seu app, nos seus dados, sem risco.
5. **Continue** → autoriza acesso ao Drive
6. Volta pro terminal. Upload comeca.

Token fica cachado em `~/Library/Caches/pydrive2fs/`. Proximas vezes, nao abre browser.

### 3.4 Verificar

- Abre a pasta no Drive — vai ver uma subpasta `files/md5/` com blobs hash
- `dvc status --cloud` — deve dizer "data and pipelines are up to date"

## Parte 4 — Automatizar (opcional mas recomendado)

### 4.1 Criar script de backup

`scripts/backup_to_dvc.sh` (ver o arquivo real no repo pra versao atual):

```bash
#!/bin/bash
set -e
TRACKED_DIRS=(data/curated data/processed data/unified)
cd "$(dirname "$0")/.."
source .venv/bin/activate

dvc add "${TRACKED_DIRS[@]}"
if [ -n "$(git status --porcelain -- data/*.dvc data/.gitignore 2>/dev/null)" ]; then
    git add data/*.dvc data/.gitignore
    git commit -m "data: snapshot $(date +'%Y-%m-%d %H:%M')"
fi
dvc push
```

Permissao:
```bash
chmod +x scripts/backup_to_dvc.sh
```

### 4.2 Plugar nos scripts de ingestao

No final de cada script Python que modifica `data/`:

```python
if __name__ == "__main__":
    main()
    # Backup DVC automatico
    import subprocess
    subprocess.run(["bash", str(Path(__file__).parent / "backup_to_dvc.sh")], check=False)
```

Rodando o ingestor, o backup acontece automaticamente no final.

## Armadilhas conhecidas (ordenadas por quanto me custaram)

### "Access blocked: app has not completed verification"

Voce esqueceu de se adicionar como test user. Passo 1.4.

### "This app is blocked" (sem a palavra "verification")

Voce esta usando o OAuth client **compartilhado do DVC**, que o Google bloqueou em 2024. Precisa criar o TEU OAuth client (Parte 1.5) e configurar em `dvc remote modify`.

### "Service Accounts do not have storage quota"

Voce tentou usar service account com Drive pessoal. **Nao funciona.** Service account so serve pra Shared Drives de Google Workspace corporativo. Apaga a service account e usa OAuth Desktop Client (Parte 1.5).

### "HTTPError 403: quotaExceeded" no push

Normalmente e service account (ver acima). Se for OAuth client proprio e acontecer, pode ser rate limit — espera 5 min e tenta de novo.

### O ID da pasta no Drive mudou?

Nao, IDs do Drive sao imutaveis. Voce pode mover a pasta, renomear, compartilhar — o ID continua o mesmo. Se precisar atualizar por algum motivo:
```bash
dvc remote modify gdrive_remote url gdrive://NOVO_ID
```

### "Meu .dvc/config.local sumiu" ou "clonei em outro Mac e nao consigo push"

O `config.local` e gitignored (correto — tem o client secret). Em novo Mac, re-executa:
```bash
dvc remote modify --local gdrive_remote gdrive_client_secret 'SEU_SECRET'
```

Se voce nao tem mais o secret: vai no Google Cloud Console → Clients → reset client secret, e re-configura.

## Checklist rapido

Se alguem te perguntar "como eu faco DVC + Drive?", estes sao os pontos:

- [ ] Projeto no Google Cloud criado
- [ ] Drive API habilitada
- [ ] Auth Platform configurada (External + test users)
- [ ] Meu email adicionado como test user
- [ ] OAuth Desktop Client criado + Client ID/Secret copiados
- [ ] Pasta no Drive criada + ID copiado
- [ ] `pip install 'dvc[gdrive]'` feito
- [ ] `dvc init` rodado
- [ ] `dvc remote add` + `modify client_id` + `modify --local client_secret`
- [ ] `dvc add` das pastas de dados
- [ ] `dvc push` feito (primeira vez abre browser)
- [ ] Hook plugado nos scripts de ingestao (opcional)

## Referencias

- `docs/dvc-runbook.md` — operacao dia-a-dia
- `scripts/backup_to_dvc.sh` — o hook real usado no projeto
- DVC docs: https://dvc.org/doc/user-guide/data-management/remote-storage/google-drive
- Google Cloud Console: https://console.cloud.google.com/
