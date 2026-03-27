# Perplexity — Setup e Extração de Dados

## O que é

Perplexity é um motor de busca com AI. Diferente dos chatbots puros (Claude, GPT, DeepSeek), combina busca web com respostas conversacionais. Os "threads" são conversas de busca com fontes citadas.

No contexto deste estudo, Perplexity representa uma **lente de uso diferente**: pesquisa exploratória orientada a busca, não conversa livre.

## Dados disponíveis

O Perplexity nao oferece export nativo. Os dados sao extraidos via Playwright (browser automation) usando um script Python custom.

### O que conseguimos extrair
- **Via API REST** (metadados ricos): uuid, slug, title, query_str, last_query_datetime, mode, display_model, query_count, search_focus, sources, first_answer, answer_preview, social_info
- **Via DOM scraping** (conteudo): mensagens user/assistant com texto completo

### O que NÃO conseguimos extrair
- Timestamps individuais por mensagem (so `last_query_datetime` por thread)
- `created_at` da conversa (API so tem `last_query_datetime`)
- Fontes/citacoes estruturadas (vem inline no texto)
- Imagens e media

### Limitacoes
- Sem API oficial — depende de scraping, pode quebrar se Perplexity mudar o frontend
- Autenticacao via perfil persistente do Playwright (cookies expiram periodicamente)
- Extração de conteudo via DOM pode perder formatação

## Setup

### Dependencias
```bash
# Dentro do venv do projeto
pip install playwright
playwright install chromium
```

### Autenticacao (primeira vez)
```bash
python scripts/perplexity-login.py
```
Abre browser, usuario loga no Perplexity, fecha o browser quando terminar. Perfil salvo em `.storage/perplexity-profile/`.

### Re-autenticacao
Se o cookie expirar, rodar `perplexity-login.py` de novo. O perfil e persistente — so precisa logar, nao reconfigura nada.

## Extração

### Export completo
```bash
python scripts/perplexity-export.py
```

O script faz:
1. Abre browser com perfil persistente (ja logado)
2. Navega pra Library
3. Pagina pela API REST (`/rest/thread/list_ask_threads`) descobrindo todos os threads
4. Navega em cada thread e extrai mensagens do DOM
5. Salva `data/raw/Perplexity Data/perplexity-full-export.json` e `threads-index.json`

### Re-export
Para atualizar os dados (novas conversas), basta rodar o script de novo. Ele exporta tudo do zero e sobrescreve os arquivos.

## Historico

A extração original usou o projeto Node.js `simwai/perplexity-ai-export` (~/Desktop/perplexity-ai-export/) como base de Playwright, mas o scraper original nao funcionou — a fase de discovery nao capturava os resultados. Escrevemos scripts custom (primeiro em TypeScript, depois portado pra Python) que chamam a API REST diretamente via `page.evaluate()`. O projeto Node.js pode ser deletado.

## Dados extraidos

- **Primeira extração:** 26/mar/2026
- **Threads:** 78
- **Mensagens extraidas:** 340
- **Periodo:** ago/2024 a mar/2026
- **Arquivos:** `data/raw/Perplexity Data/perplexity-full-export.json`, `threads-index.json`
