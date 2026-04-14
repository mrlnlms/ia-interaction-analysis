# 00-genese — storyline (rascunho validado)

> Rascunho de narrativa do começo do projeto. **Todos os blocos abaixo foram validados frase a frase pelo Marlon em sessão de 13-14/abr/2026** — não é draft IA-gerado como o `BRIEFING-genese-notebook.md` ou versões anteriores do `00-genese.qmd`.
>
> Estrutura provisória em duas partes. A separação final (notebooks distintos, seções, callouts técnicos) será definida depois. Por enquanto, fica marcada a transição entre conceitual/metodológico e técnico.

---

## Parte I — A gênese

Dia 24 de fevereiro de 2026 foi um dia normal de trabalho: tocando análise de NPS pra cliente, comparando embeddings num pipeline de WhatsApp, mexendo na CLI nova do Obsidian pra gerar um overview do meu vault. No meio disso, esbarrei num comando do Claude Code que eu não conhecia: `/insights`. Rodei por curiosidade. E o que voltou foi análise de texto sobre *mim* — meu ritmo, minhas fricções, um perfil: *"prolific, iterative builder"*. Levei um choque. No dia seguinte, cheguei a postar sobre isso no LinkedIn. Mas isso desdobrou em outras coisas.

Onze dias depois do post, em **8 de março** por volta das 19h25, abri cada uma das AIs que eu usava — chatgpt, qwen, deepseek, gemini (nas duas contas), perplexity, codex — e colei o mesmo prompt em todas, uma atrás da outra, em meia hora:

> *"Estou fazendo um BACKUP COMPLETO do meu perfil nesta conversa para fins de arquivamento e RESTORE futuro. Quero que você extraia e me entregue o MAIOR VOLUME POSSÍVEL de informações..."*

Um arquivo de perfil por AI. O resultado ficou meio bagunçado — não era feito pra virar isso aqui. Na época não tinha relação nenhuma com este projeto.

Um mês depois do post, dia **26 de março de 2026**. Manhã inteira num projeto antigo de mixed methods. **13h23**, mandei no claude_ai:

> *"sabe se é possível acessar os chats do chatGPT de alguma forma automatizada? [...] Tipo um backup local mesmo."*

**13h42**, mesma coisa no gemini: *"Como faço para baixar os chats das sessões aqui do Gemini?"*. **14h01**, no Claude Code: *"Where are Claude Code conversation history files stored on disk?"*. **14h26**, `/init` numa pasta nova no Desktop chamada `AI Interaction Analysis`. Em pouco mais de uma hora, a dúvida virou projeto.

Na madrugada do dia seguinte, **3h16**, abri uma conversa no claude_ai e classifiquei o que estava fazendo:

> *"É um projeto híbrido entre quatro coisas: 1. Personal informatics / quantified self. 2. Autoetnografia digital. 3. Estudo longitudinal N=1. 4. Research data pipeline. Então eu classificaria como: um estudo autoetnográfico longitudinal, orientado por dados, sobre interação humano-IA."*

Dez minutos depois: *"nao tenho teoria nenhuma.. kk me ajuda niso"*. Contei o fio — tinha saído do Notion pro Obsidian, rodado arqueologia nos projetos antigos — e às **3h58** já explicava a prática: *"muitas vezes a mesma pergunta/prompt pra todos eles pra ver as diferentes respostas"*.

---

## Parte II — A viabilidade da coleta

*Antes de qualquer análise, teve um sub-projeto: provar que dava pra baixar os dados. Cada plataforma tinha um formato, um limite, uma barreira.*

**Na manhã seguinte, 9h16**, abri o Claude Code: *"Conhece o projeto já? Que pé estamos?"*. **9h25**: como exportar histórico do Gemini. **12h20**: checar qual timestamp cada plataforma expõe. **13h46**, descobri que o ChatGPT não tinha export automático funcionando:

> *"saca que falta o GPT né.. olha essa bosta: [link reddit r/ChatGPTcomplaints] oa caras são muito filhos da puta"*

*(próximos blocos: Gemini via Playwright, extensão Chrome pro ChatGPT, NotebookLM RPC map, manual saves — a serem escritos)*

---

## Notas sobre o rascunho

- **Voz**: 1ª pessoa (regra `feedback_first_person_voice`)
- **Vocabulário**: palavras do Marlon em citação direta e nas passagens descritivas. Evitadas expressões IA-cunhadas como "3 gestos", "catalisador", "infraestrutura mental"
- **Horários**: todos em BRT (pós-fix de timezone 13/abr)
- **Sessões recuperadas**: o 24/fev 18:10 só apareceu no dataset após o fix de órfãs CC (ver `docs/research/timezone-fix-historico.md`)
- **Separação conceitual/técnico**: intenção do Marlon é manter mas organizar. Definição final pendente.
