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
| 2 | [seen] | `/Users/mosx/Desktop/workbench/Linkedin Posts/` | — (autoral) | Post de LinkedIn do próprio Marlon que **trata sobre o tema do projeto** (interação humano-AI / Claude Code). Não é chat com AI — é output autoral. 5 arquivos: `Linkedin Claude Code Session status Report.md` (3.3KB, 25/fev), `V2.md` (8.3KB, 27/fev), `v3.md` (3.2KB, 26/fev), `V4.md` (3.1KB, 25/fev), `linkedin final.md` (3.0KB, 25/fev) | — | Material adjacente à base — possível candidato a "documento de pesquisa do próprio sujeito sobre o objeto de pesquisa". Decidir tratamento depois (citação no canônico? anexo metodológico?) |
| 3 | [input] | `/Users/mosx/Desktop/AI Interaction Analysis/Screen Recording 2026-04-27 at 22.36.55.mov` | — (meta) | Gravação do processo de download dos arquivos OpenAI via privacy.openai.com (janela GDPR de 4 dias — 27/abr/2026 era o último). Link: https://privacy.openai.com/policies/en/. **Capítulo 2 da fricção OpenAI** — capítulo 1 foi 27/mar/2026 (export oficial quebrado desde 13/fev/2026, 87% dos dados invisíveis sem workaround manual, ver memory `project_openai_export_friction.md`). **~300MB no export atual** (sem comparação com anterior). **Decisão**: export OpenAI será tratado FORA do projeto `multi-ai-session-data-extractor/` — não faz sentido morar lá. Material guardado pra discussões futuras sobre operação GDPR + comparação com captura via API | — | Pra futuras sessões: janela GDPR pode ser periódica/recorrente, reagir rápido. Cross-ref: memory `project_openai_export_friction.md` (atualizada com capítulo 2). |

---

## Próximos passos quando o registro crescer

1. Cruzar cada entry com `data/unified/` (query por título/conteúdo) pra identificar duplicatas
2. Pros `[new]` — decidir estratégia de parsing (manual save? novo parser?)
3. Pros `[input]` — considerar se vale ter uma tabela auxiliar de "materiais externos citados em conversas"

---

## Chats classificados (categorização adjacente à base unified)

Seção complementar ao inventário de filesystem. Aqui entram **classificações de chats que já vivem na base `data/unified/`** cuja categoria não é automaticamente capturada pelo enrichment (nb 13-15) e merece uma etiqueta explícita pra iterações futuras.

Cada entrada traz: **overview do arco do chat** (início → meio → fim) e **tags/códigos** que podem virar semente da próxima rodada de categorização — evitando redescobrir do zero um recorte que já foi reconhecido manualmente.

### Categoria: Provas — MBA USP/ESALQ Data Science & Analytics

- **Plataforma:** todas em `claude_ai` (zero em outras fontes — busca confirmada)
- **Professores:** Wilson Tarantin Jr. (módulos 01-03), Luiz Paulo Fávero (módulo 04)
- **Período:** nov/2025 — abr/2026
- **Material de apoio:** `/Users/mosx/Desktop/Data Science & Analytics/classes/curso-ds-stats-provas-linkagem.md` (linkagem prova↔aula, fora do repo) e os próprios mds em `classes/<módulo>/<aula>/tests/` (15 mds no total, distribuídos no vault)
- **Status final (24/abr/2026):** 15 avaliações feitas catalogadas (10 com nota 10, 4 com nota 9, 1 sem nota registrada), 2 perdidas (ACSM I 13/01 zero e Logística II 17/03 zero), 1 pendente (Multinível II 14/04). Script reprodutível em `scripts/generate_usp_provas_md.py`.

| # | Data | conv_id | Chat | Overview (início → meio → fim) | Blocos de prova | Tags |
|---|---|---|---|---|---|---|
| 1 | 2025-11-19 | `889185f8-4051-4d02-bf2a-753ce81332fa` | [Entendendo data wrangling: conceitos e etapas](https://claude.ai/chat/889185f8-4051-4d02-bf2a-753ce81332fa) | Abre como dúvida conceitual sobre Data Wrangling e definição de mediana. A partir do seq 5 vira prova sem marcador explícito: 5 Q de Fundamentos de Estatística + Python/pandas (assimetria/curtose, qui-quadrado, Pearson, `pd.Series`, `.drop`) + 6 Q de Clustering I/II (dendrograma, encadeamento, dissimilaridade). Fecha com Q sobre nº final de clusters. | Fundamentos+Python (5 Q), Clustering I/II (6 Q) | `prova`, `usp-mba-ds`, `prova-hibrida`, `fundamentos-estatistica`, `python-pandas`, `clustering`, `prof-wilson-tarantin` |
| 2 | 2025-12-11 | `2c8b8fee-cda8-452d-a9c5-5024302d1939` | [USP: Provas K-Means + PCA](https://claude.ai/chat/2c8b8fee-cda8-452d-a9c5-5024302d1939) | Prova contínua cobrindo 4 aulas em 3 sub-blocos explícitos, cada um anunciado por marker do próprio usuário (`AGORA FOCADO EM PCA`, `PCA AULA 2`). Respostas longas do Claude com análise alternativa-por-alternativa. Clustering → PCA I → PCA II. | Clustering I+II (10 Q), PCA I (10 Q), PCA II (10 Q) | `prova`, `usp-mba-ds`, `unsupervised-ml`, `clustering`, `k-means`, `pca`, `analise-fatorial`, `prof-wilson-tarantin` |
| 3 | 2026-02-12 | `ee1df088-4376-442d-8f49-a5531a331c49` | [Resolução de questões de estatística](https://claude.ai/chat/ee1df088-4376-442d-8f49-a5531a331c49) | Abertura informal "me ajuda a responder questões". Bloco ACM II (matriz de Burt, mapa perceptual, dimensões) → transição "agora vamos falar sobre Regressão I" → bloco Regressão I completo (intercepto, MQO, R², significância). Encerra com desvio off-topic do usuário pra análise de VoC/NPS. **Descoberta**: doc de linkagem original marcava Regressão I como "parcial/interrompido" — na verdade está completa aqui. | ACM II (10 Q), Regressão Simples e Múltipla I (10 Q) | `prova`, `usp-mba-ds`, `unsupervised-ml`, `supervised-ml`, `acm`, `regressao-simples-multipla`, `prof-wilson-tarantin` |
| 4 | 2026-02-19 | `9028427f-a09b-4aff-a175-70e185e7423d` | [Avaliação de aprendizado não supervisionado](https://claude.ai/chat/9028427f-a09b-4aff-a175-70e185e7423d) | Dois blocos explícitos com título e resumo "Avaliação Finalizada" + nota (9/10 em ambos). Primeiro bloco é exercício transversal de Unsupervised (combinações PCA/Cluster/MCA). Segundo bloco é Regressão II (MQO, dummies, outputs OLS do `statsmodels`, mapas de calor). Respostas do Claude com análise item-a-item. | Unsup. Exercícios Aplicados (10 Q, 9/10), Regressão II (10 Q, 9/10) | `prova`, `usp-mba-ds`, `unsupervised-ml`, `supervised-ml`, `regressao-simples-multipla`, `statsmodels`, `prof-wilson-tarantin` |
| 5 | 2026-03-19 | `be6055d3-f4d5-46a6-bcdc-ec674d1036ab` | [Respostas de estatística](https://claude.ai/chat/be6055d3-f4d5-46a6-bcdc-ec674d1036ab) | Usuário abre pedindo "responda a opção de 1 a 4" — define modo curto. 3 blocos explícitos (todos com "Avaliação Finalizada" + nota). Regressão III (Box-Cox, dummies, Shapiro-Francia, Stepwise) → Regressão IV (Tolerance/VIF, multicolinearidade, heterocedasticidade) → Logística Binária I (logito, máxima verossimilhança, probabilidade vs chance). Fecha com "cabou, tks!". Racional só aparece quando o usuário intercala "explica". | Regressão III (9/10), Regressão IV (9/10), Logística Binária I (10/10) | `prova`, `usp-mba-ds`, `supervised-ml`, `regressao`, `box-cox`, `multicolinearidade`, `heterocedasticidade`, `logistica-binaria`, `prof-wilson-tarantin` |
| 6 | 2026-04-15 | `d6e83af7-4b0b-46a8-beee-a48ec217408a` | [Prova de estatística](https://claude.ai/chat/d6e83af7-4b0b-46a8-beee-a48ec217408a) | Abre com "vamos fazer uma provinha" — Claude inicia gerando uma prova própria, mas o usuário cola a prova real da USP e pede pra só responder. 3 blocos explícitos com "Avaliação Finalizada". Contagem I (Poisson, superdispersão, Cameron-Trivedi) → Multinível I (HLM, modelos nulos, aninhamento) → Contagem II (BNeg, zero-inflation, Vuong). Usuário pede "explica" algumas vezes (especialmente Multinível), gerando racional extra. | Contagem I (10/10), Multinível I (9/10), Contagem II (9/10) | `prova`, `usp-mba-ds`, `supervised-ml`, `contagem`, `poisson`, `negative-binomial`, `zero-inflation`, `multinivel`, `hlm`, `prof-wilson-tarantin` |

**Total:** 6 chats · 14 blocos de prova · 141 questões · 24 imagens (assets)

**Aulas perdidas** (registrado pelo Marlon, prova não realizada): ACS I (2026-01-13), Logística Binária/Multinomial II (2026-03-17).
**Aula pendente:** Multinível II (2026-04-14) — marcada pra "fazer em breve".

**Notas de uso como semente de categorização:**
- Todos os 6 chats compartilham padrão estrutural (blocos "Assinale"/"Questão N", "Avaliação Finalizada", formato respostas do Claude). Detectáveis por heurística `count("assinale") >= 3` na base unified.
- A tag `prova-hibrida` marca o caso onde a prova se disfarça de dúvida conceitual (chat #1 do registro) — pode existir noutros chats e vale rodar busca dedicada.
- Tags de aula específica (`clustering`, `pca`, `regressao`, etc) alinham com o vocabulário já existente em `data/curated/topics_vocabulary.parquet` — podem ser promovidas diretamente na próxima rodada do nb 13-15.
