# Registro de chats e inputs achados no filesystem

Registro contínuo (rolling) de arquivos encontrados no filesystem que são **conversas completas com AI** ou **inputs que foram usados em chats** (PDFs, transcrições, anotações, materiais didáticos, etc.).

**Objetivo:** mapear o path assim que o achado aparece, pra não perder de vista quando for integrar/analisar depois. Complementa (não substitui) `inventario-txt-filesystem.md`, que foi um levantamento pontual de 31/mar/2026 de `.txt` no Desktop.

## Legenda de status

- `[ ]` — registrado, não verificado
- `[seen]` — abri e conferi que é AI-related, ainda não classificado
- `[new]` — conteúdo novo, elegível pra integração no pipeline
- `[dup]` — já existe no unified (cruzar com `conversation_id`)
- `[skip]` — não vale integrar (input bruto, material didático, scratch)
- `[input]` — não é chat, é **material que foi input de chat** (PDF de aula, anotação, etc.)

## Convenção

Cada linha registra um arquivo único. Paths absolutos. Quando souber a fonte (AI usada), modelo, ou conversa associada no unified, preencher. Quando não souber, deixar em branco e marcar `[seen]` ou `[ ]`.

---

## Achados

| # | Status | Path | Fonte (AI) | Contexto / Projeto | conv_id | Notas |
|---|---|---|---|---|---|---|
| 1 | [seen] | `/Users/mosx/Desktop/Data Science & Analytics/classes/01 - Fundamentos de Estatística - Wilson Tarantin Junior/2025-10-17 Fundamentos de Estatística I/_ai/qwen/qwen-sintese.md` | Qwen | MBA USP/ESALQ Data Science — aula 2025-10-17 "Fundamentos de Estatística I" (prof. Wilson Tarantin Junior). Relatório unificado AI (PDF didático + anotações .md da aula ao vivo) | | 11.6KB, modificado 2025-11-19. Conteúdo é output estruturado do Qwen integrando material do curso. Verificar se está no export Qwen (`data/raw/Qwen Data March 26/`) |

---

## Próximos passos quando o registro crescer

1. Cruzar cada entry com `data/unified/` (query por título/conteúdo) pra identificar duplicatas
2. Pros `[new]` — decidir estratégia de parsing (manual save? novo parser?)
3. Pros `[input]` — considerar se vale ter uma tabela auxiliar de "materiais externos citados em conversas"
