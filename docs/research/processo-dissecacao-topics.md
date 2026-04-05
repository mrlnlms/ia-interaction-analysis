# O problema da categorização em camadas — registro de processo

Data: 02/abr/2026
Sessão: dissecação de project_groups e emergência do modelo de topics

---

## 1. O ponto de partida

Ao final da rodada 1 de enrichment, tínhamos 34 `project_groups` — uma camada de normalização cross-plataforma que agrupava projetos equivalentes entre Claude.ai, ChatGPT, Claude Code, Codex e Gemini CLI. 166 mapeamentos individuais, cobertura de 60.8%. O campo `project` nativo de cada plataforma (pastas, paths, nomes de projeto) foi preservado; o `project_group` vivia acima como rótulo humano.

A rodada 2 propunha duas etapas: (1) tipar os groups por natureza (projeto, tema, atividade...) e (2) dissecar os groups por dentro, conversa a conversa, verificando se o agrupamento fazia sentido ou se escondia heterogeneidade.

A tipagem (etapa 1) foi relativamente direta — 34 groups receberam um `group_type`. A dissecação (etapa 2) é que revelou um problema conceitual que não estava claro antes de começar.

## 2. O primeiro modelo: overrides e migrações

A abordagem inicial para a dissecação foi pensar em termos de **correção**: se uma conversa estava no group errado, ela migrava para outro. O notebook foi estruturado com:

- `dissection_overrides`: dicionário conversation_id → novo group
- `group_renames`: renomear groups inteiros
- `groups_extintos`: groups cujas conversas foram todas redistribuídas

O primeiro caso testado foi "Smiles, Whatsapp Interaction" — um group de multi-membership com apenas 2 conversas. Uma conversa era sobre WhatsApp analytics, outra sobre pesquisa para apresentação. Elas foram "migradas": uma para "Whatsapp Interaction", outra para um novo group "Smiles Research". O group original foi declarado extinto.

Isso funcionou para 2 conversas. O modelo parecia razoável.

## 3. O caso que quebrou o modelo

O segundo caso foi "TCC Mercado Pet" — 16 conversas, todas do ChatGPT, projeto nativo "ESPM - Mercado Pet". Ao examinar conversa a conversa, dois clusters emergiram:

- **ago/2023 (6 conversas)**: aulas de estatística da ESPM — o aluno colava chats de aula e pedia síntese, extração de referências, reformatação → topic: **Estatistica_ESPM**
- **fev/2024 (9 conversas) + abr/2025 (1 conversa)**: tudo relacionado ao questionário do TCC — entender o instrumento, data wrangling (regex, fórmulas no Sheets), e revisão metodológica das possibilidades estatísticas para n=100 → topic: **Questionário Review - TCC Mercado Pet**

A primeira tentativa de classificação tratou as 9 de fev/2024 como "core do TCC" — um topic separado do Questionário Review. Isso gerou uma linha "TCC Mercado Pet → TCC Mercado Pet" na tabela de decomposição, que era nonsense. Só depois de ver o dado na tabela ficou claro que as 9 conversas de fevereiro e a 1 de abril eram a mesma coisa: trabalho em cima do questionário. A separação em "core" vs "review" era artificial — todo o trabalho com o instrumento de pesquisa era Questionário Review.

Essa correção tardia revelou mais uma camada do problema: **mesmo dentro de um case aparentemente simples, a classificação inicial pode estar errada, e só se percebe ao ver os dados na tabela**. O notebook como ferramenta de verificação — renderizar, olhar, corrigir — não é opcional.

A tentativa de registrar os clusters no modelo de overrides gerou outros problemas:

**Problema 1 — A hierarquia se rompia.** Se as 6 conversas de aula "migravam" para "Estatistica_ESPM", elas perdiam a ligação com "TCC Mercado Pet". No futuro, ao olhar por project_group, o TCC apareceria com 10 conversas em vez de 16. A informação de que as aulas de estatística foram feitas *no contexto* do TCC desaparecia.

**Problema 2 — O TCC Mercado Pet não estava errado.** Diferente do caso Smiles (onde o multi-membership forçava duas conversas de natureza distinta para um mesmo rótulo), o agrupamento "TCC Mercado Pet" era correto. As 16 conversas *estavam* relacionadas ao TCC. O que faltava era uma camada mais fina que dissesse *o que* dentro do TCC cada conversa abordava.

## 4. A confusão conceitual

O que estava acontecendo era uma confusão entre duas operações fundamentalmente diferentes:

**Operação A — Correção/Validação.** O project_group da rodada 1 estava errado ou era ambíguo. Conversas precisam ser movidas para o group correto. O grupo original pode deixar de existir. É o caso do "Smiles, Whatsapp Interaction".

**Operação B — Decomposição semântica.** O project_group está correto, mas contém atividades/tópicos distintos que merecem rótulos próprios. As conversas não saem do group — ganham uma camada adicional de significado. É o caso do "TCC Mercado Pet".

O modelo de overrides tratava ambas como a mesma coisa: mover conversas entre groups. Mas a Operação B não move nada — ela adiciona.

## 5. O insight que unificou

A virada conceitual veio de uma pergunta simples: **e se a gente não extinguir o "Smiles, Whatsapp Interaction"?**

Se o group permanece como está (estável, nunca muda), a dissecação da Smiles se torna a mesma operação que a do TCC: abrir o group por dentro e atribuir tópicos. "Whatsapp Interaction" e "Smiles Research" não são destinos de migração — são *topics* dentro de "Smiles, Whatsapp Interaction".

Isso eliminou a distinção entre Operação A e Operação B. Tudo é Operação B. O `project_group` é a camada estável da rodada 1 que nunca muda. A dissecação só adiciona a camada de `topic` por dentro.

## 6. O modelo de topics

A hierarquia resultante:

```
group_type        — natureza macro (projeto-academico, tema, smiles-projeto...)
  project_group   — agrupamento cross-plataforma, estável (TCC Mercado Pet)
    topic         — o que de fato estava sendo feito (Estatistica_ESPM)
      topic_type  — natureza do topic (tema, atividade, exploring-ideas, grunt-work...)
      [topic_secondary] — dimensao complementar opcional (ex: "Amostragem", "statistics")
        project   — nome nativo da plataforma (ESPM - Mercado Pet)
          chats   — conversas individuais
```

Regras operacionais:

1. **project_group nunca muda.** É o resultado da rodada 1. Estável.
2. **Toda conversa tem um topic.** Se não foi dissecada, `topic = project_group` (herança por default).
3. **Cada topic tem um topic_type.** Topics herdados herdam o `group_type` do project_group.
4. **Novos topics emergem da dissecação.** O pesquisador examina as conversas, decide o topic, registra no notebook.
5. **topic_secondary é opcional.** Só preenche quando a conversa tem duas dimensoes que merecem ser preservadas — ex: uma conversa de projeto (topic = "Goomer - Pesquisa de Preços") que é fundamentalmente sobre amostragem (topic_secondary = "Amostragem"). Sem topic_secondary, a informacao do assunto transversal se perderia. O topic_secondary é por conversa (não por topic), permitindo que conversas do mesmo topic tenham secondaries diferentes.

A diferença entre `group_type` e `topic_type` é de escopo: `group_type` descreve a natureza do project_group como um todo; `topic_type` descreve a natureza de cada atividade dentro dele. Um project_group tipado como "projeto-academico" pode conter topics de tipo "tema" (aulas de estatística) e "atividade" (revisão de questionário).

O `topic_secondary` captura uma dimensao ortogonal ao topic. O topic responde "o que estava sendo feito" (projeto Goomer, aulas ESPM). O secondary responde "sobre qual assunto transversal" (amostragem, statistics, data-visualization). Isso permite rastrear temas que atravessam project_groups sem duplicar conversas ou criar topics artificiais.

## 7. As dificuldades técnicas

Além do problema conceitual, a implementação trouxe fricções:

**Multi-memberships quebravam consultas.** No parquet, "Smiles, Whatsapp Interaction" é uma string. Na explosão para análise (split por vírgula), ela vira "Smiles" e "Whatsapp Interaction" separados. O código de decomposição procurava o group no DataFrame explodido e não encontrava. Solução: usar o DataFrame do parquet original (antes da explosão) para localizar conversas de multi-memberships.

**A tabela agregada escondia multi-memberships.** O "Mapa de tipos" concatenava project_groups por group_type usando vírgula — o mesmo separador que os multi-memberships usam no nome. "Obsidian Qualia Coding, Obsidian Mirror Plugin" é UM group, não dois. Solução: multi-memberships viram rows individuais na tabela, separados dos tipados que continuam concatenados.

**Dados de plataforma ausentes.** Conversas do Claude.ai não têm campo `project` no export — a relação conversa↔projeto foi reconstruída manualmente na etapa anterior e vive em `conversation_projects`. A tabela de registro de topics precisava de fallback: se `project` é nulo, buscar em `conversation_projects`. Sem isso, conversas do Claude.ai apareciam sem a cadeia completa.

**Ordem de apresentação.** A sequência natural de trabalho é: examinar, decidir, registrar, conferir. Mas no notebook a conferência precisa mostrar o mais recente primeiro (o que acabou de ser decidido), não o mais antigo. As tabelas foram invertidas (prepend em vez de append) para que novos itens apareçam no topo.

## 8. O fluxo que emergiu

Após várias iterações de layout e lógica, o notebook estabilizou numa estrutura de trabalho:

1. **Dados** (code-fold): dicionários de `topic_assignments`, `topic_type_map`, `topic_secondary`, `groups_dissecados`
2. **Progresso**: X de Y project_groups dissecados, N topics explícitos
3. **Mapa de tipos** (abas):
   - *Por tipo (agregado)*: group_type → project_groups concatenados
   - *Checklist*: uma row por project_group, pendentes no topo, dissecados em verde
4. **Resultados da dissecação** (abas):
   - *Decomposição*: visão macro — group_type → project_group → topic (topic_type), contagem, percentual
   - *Registro*: visão micro — cada conversa com cadeia completa (título, source, project plataforma, project_group, topic, topic_type, secondary)

O fluxo de trabalho para dissecar um group:

1. Pesquisador escolhe um group na checklist
2. Na conversa com a AI, examina as conversas uma a uma (conteúdo, contexto, período)
3. Decide os topics e topic_types
4. Registra nos dicionários do notebook
5. Renderiza e confere nas duas abas de resultados
6. Group aparece como "dissecado" na checklist

## 9. O ciclo — por que foi tão difícil chegar aqui

O que torna esta sessão relevante como registro de processo não é o modelo final (que, visto de fora, é simples: uma hierarquia de 4 camadas). É a quantidade de voltas que foram necessárias para chegar nele. A dificuldade não era técnica — era conceitual. E ela se manifestava como um ciclo que se repetia:

**Decidir → implementar → ver o resultado → perceber que está errado → voltar.**

Cada volta parecia resolver o problema, mas revelava uma nova premissa errada que estava invisível até aquele momento. Não é que as decisões fossem irrefletidas — elas faziam sentido no momento. O problema é que categorizar dados reais é um ato de descoberta, não de execução. O pesquisador não sabe como os dados se organizam até tentar organizá-los. E cada tentativa muda o entendimento do que "organizar" significa.

Exemplos concretos do ciclo nesta sessão:

1. **Começou com "tipagem" dos groups guarda-chuva.** A AI entendeu como renomeação e alterou nomes no parquet, nos de/para do notebook, nos docs. Tudo errado — era só adicionar um type, não renomear. Revert completo.

2. **Modelo de overrides parecia funcional** após o caso Smiles (2 conversas migradas, group extinto). Aplicou ao TCC e apareceu "TCC Mercado Pet → TCC Mercado Pet" na tabela — nonsense que revelou que migração não era a operação certa.

3. **Separou correção (Smiles) de decomposição (TCC)** como duas operações distintas. Gerou complexidade no código (dois tipos de override, groups extintos, migrações). Até perceber: e se não extinguir nada? Se tudo for decomposição? A unificação simplificou tudo.

4. **Implementou o modelo de topics** com herança (conversas não listadas herdam topic = project_group). Parecia elegante. Dissecou o Heatmap (15 conversas, topic único) e nenhuma apareceu na tabela de registro — porque nenhuma estava no dict. O conceito de "herança" era teoricamente correto mas operacionalmente invisível. Toda conversa dissecada precisa estar no dict, ponto.

5. **Classificou 9 conversas do TCC como "core"** (topic = TCC Mercado Pet, topic_type = projeto-academico). Ao ver na tabela: 9 linhas de "projeto-academico" ao lado de 1 "Questionário Review". Estava errado — as 9 eram trabalho com o questionário também. Reclassificou.

6. **Cada tabela nova expunha um furo.** Adicionar a coluna "project (plataforma)" mostrou que conversas do Claude.ai ficavam sem dado — precisou de fallback no conversation_projects. Adicionar "group_type" na decomposição mostrou que multi-memberships não tinham tipo — precisou de label "multi-membership". A tabela agregada concatenava multi-memberships com vírgula, que é o mesmo separador do nome deles — precisou separar em rows individuais.

O padrão subjacente: **o pesquisador só consegue articular o que quer depois de ver o que não quer.** A tabela renderizada é o espelho. Sem ela, a decisão fica no abstrato e parece correta. Com ela, as inconsistências saltam. É por isso que o ciclo decidir → implementar → ver → corrigir não é ineficiência — é o método. A categorização de dados qualitativos multi-plataforma não tem atalho. A clareza é produto da iteração, não premissa dela.

A AI neste processo teve um papel ambíguo. Por um lado, acelerava a implementação (montar tabelas, renderizar, buscar dados). Por outro, introduzia suas próprias premissas (herança por default, overrides como modelo, separar "core" do TCC) que geravam voltas adicionais. O pesquisador precisava corrigir tanto os dados quanto a AI — duas camadas de alinhamento simultâneo. A sessão durou horas não porque o trabalho era volumoso (4 groups, 38 conversas), mas porque cada decisão abria uma negociação sobre *como* o trabalho deveria ser feito.

## 10. O que ficou como aprendizado

**A estrutura dos dados multi-plataforma é inerentemente caótica.** Cada plataforma tem sua própria noção de "projeto" (pasta, path, tag nativa, ou simplesmente nada). A normalização cross-plataforma (rodada 1) resolveu uma camada, mas revelou que dentro dos groups normalizados existe mais heterogeneidade do que o rótulo sugere.

**O primeiro instinto foi corrigir — o certo era adicionar.** A lógica de "mover conversa de um group para outro" (overrides, migrações, extinções) era uma abordagem destrutiva que rompia a cadeia de proveniência. A conversa de aula de estatística *veio* do projeto ESPM - Mercado Pet no ChatGPT → *pertence* ao group TCC Mercado Pet → *é sobre* o topic Estatistica_ESPM. Cada camada é verdadeira simultaneamente. Apagar uma para "corrigir" outra perde informação.

**O modelo só ficou claro depois de falhar — mais de uma vez.** A tentativa de usar overrides para o caso do TCC é que expôs o problema. "TCC Mercado Pet → TCC Mercado Pet" na tabela de decomposição foi o sinal de que o modelo não comportava o que estava acontecendo. Sem essa falha, a distinção entre correção e decomposição não teria emergido. E mesmo depois do modelo de topics estar implementado, a classificação inicial do TCC estava errada: 9 conversas foram tipadas como "core do TCC" quando na verdade eram todas sobre o questionário. Só ao ver a tabela renderizada — com "TCC Mercado Pet" como topic ao lado de "Questionário Review" — ficou óbvio que a separação era artificial. A correção exigiu voltar, reclassificar, e re-renderizar.

**A visualização guia o pensamento — e expõe erros que o raciocínio verbal esconde.** A decisão de manter o "Smiles, Whatsapp Interaction" como group estável (em vez de extingui-lo) só surgiu ao ver a tabela de decomposição mostrando resultados inconsistentes. A classificação errada do TCC só foi percebida ao ver a tabela de registro com 9 linhas "TCC Mercado Pet / projeto-academico" que deveriam ser "Questionário Review". A cada iteração de layout — adicionar uma coluna, mover uma seção, criar uma aba — o modelo conceitual ficava mais claro. O notebook não é só registro; é ferramenta de pensamento e verificação.

**Multi-memberships são cidadãos de segunda classe em todo o pipeline.** Aparecem como strings com vírgula que quebram em qualquer split, somem em qualquer explosão, e confundem qualquer concatenação. O tratamento deles precisou ser explícito em cada tabela: usar o DataFrame original (não explodido), separar em rows individuais na agregação, usar label "multi-membership" como tipo. Não é um edge case — são 4 groups que representam 207 conversas.

## 11. Estado atual

34 de 34 project_groups dissecados + 2 standalone (Dasa, Portfolio). 4 standalone pendentes (Academics, Personal, Studies, Work and Jobs).

A hierarquia `group_type → project_group → topic (topic_type, [topic_secondary]) → project (plataforma) → conversas` está implementada e validada.

### Sessoes 1-3 (02-03/abr/2026): 34/34 groups

- **Smiles, Whatsapp Interaction**: multi-membership, 2 conversas, 2 topics distintos
- **TCC Mercado Pet**: 16 conversas, 2 topics (Estatistica_ESPM / learning, Questionário Review / survey-critique)
- **Ernesto**: 5 conversas, 2 topics (Business Thinking / exploring-ideas, Grunt Work / grunt-work)
- **Heatmap**: 15 conversas, topic único (Heatmap / deep-dive)
- **Estatistica e Teoria**: 59 conversas, 25 topics. O group mais heterogeneo — revelou topic_secondary e conversas cross-group
- **Sicredi**: 93 conversas, 5 sub-projects. Introduziu topic_type "sub-project"
- **Youtube_Gemini Skill**: 1 conversa, micro-project
- **obsidian-e2e-visual-test-kit**: 1 conversa, micro-project
- **Obsidian Qualia Coding, Obsidian Mirror Plugin**: 162 conversas (multi-membership). Revelou bug no parser
- **Estapar, GT Mixed Analysis**: 3 conversas cross-group
- **Sicredi, GT Mixed Analysis**: 3 conversas cross-group
- **CLI Exploration**: 17 conversas, 7 topics. Catch-all com sessoes abortadas
- **Obsidian Vault Exploration**: 2 conversas
- **DataLab GAS, Estapar, Eduzz NPS**: 39 conversas, 6 topics
- **DataLab GAS**: 12 conversas, macro-projeto completo
- **GT Mixed Analysis**: 117 conversas, 4 topics (Pre-GT, GT ativo, Isomorfismo, Qualia Coding)
- **Whatsapp Interaction**: 21 conversas
- **Eduzz NPS**: 35 conversas
- **Unimed Meiuca**: 22 conversas
- **Caju**: 17 conversas
- **AI Interaction Analysis**: 15 conversas
- **Estapar**: 12 conversas
- **Print Meiuca**: 44 conversas
- **Indrive Try**: 64 conversas
- **Onboarding Smiles**: 45 conversas
- **Onboarding More**: 2 conversas
- **Club Smiles**: 45 conversas
- **TQSA + Observatorio + DeepVoC**: 75 conversas → Observatorio VoC unificado
- **Qualia Core (+transcript)**: 76 conversas
- **Obsidian Qualia Coding**: 143 conversas
- **Obsidian Mirror Plugin**: 105 conversas

### Sessao 4 (03/abr/2026): Dasa + Portfolio

- **Dasa** (88 convs → 8 topics): Dasa_Nav Pro (15), Dasa_Notificações (7), Dasa_UX Roadmap (20), Dasa_Hotjar (5), Dasa_Engajamento Médico (7), Dasa_Labels (14), Dasa_Painel Médico (14), Dasa_PDI (7). Todas ChatGPT, jan/2023-mar/2025. Bloco intenso jan-jun/2023 + retornos pontuais. Uso fragmentado (muitas conversas de 2-4 msgs, GPT-3.5 da época).

- **Portfolio** (283 convs → 20+ topics): O group mais heterogeneo e trabalhoso. Projeto nativo "Projects" e "Knowledge Management" do ChatGPT funcionavam como catch-all. A dissecacao revelou:
  - **Reclassificacoes massivas cross-group**: conversas do Portfolio pertenciam a Finances C6 GAS (+12), Obsidian Mirror Plugin (+13), Chrome Bookmarks Exporter (+6), DataLab GAS (+3), Goomer - Pesquisa de Precos (+3), Dasa_Nav Pro (+1), TCC MBA (+1), Basic Statistics (+1), GT Mixed Analysis (+1)
  - **Notion Projects como macro-projeto**: 69 conversas cobrindo portfolio building manual (Claude.ai jun-ago/2025) + Archaeologist CLI (mar/2026) + carreira. Duas fases do mesmo esforço — organizar 296 projetos de 20 anos de carreira
  - **PKM como tema transversal**: 34 conversas de Zettelkasten, organização de pastas, tradução de termos pra YAML. Precursor tanto do Notion Projects (organizar vida) quanto do Mirror Plugin (sistematizar vault)
  - **Notion Project Management**: 14 conversas de jan/2023, task manager no Notion — projeto distinto do Notion Projects (portfolio)
  - **Topics standalone pequenos**: DaVinci Resolve (2), Inversores de Controle (1), Newsletter UX (2), Briefing (1), Figma Plugin (1), Youtube Video (1), IA Ethics (1), Uplift (1)

  **Achado principal**: o project_group "Portfolio" era na verdade um gradiente temporal de um mesmo esforço — organizar a vida profissional — que evoluiu de chats manuais (ChatGPT 2023) → reflexões e dossiers (Claude.ai 2025) → automação com Archaeologist (Claude Code 2026). O secondary "portfolio-organization" conecta as 3 fases.

### Sessao 5 (03-04/abr/2026): Work and Jobs + Personal (parcial)

- **Work and Jobs** (75 convs → 4 topics): Tudo ChatGPT, mar/2023-abr/2025. Clusters definidos pelos projetos nativos:
  - **CV & LinkedIn** (44 convs): construcao de CV, bio LinkedIn, descricoes de experiencia (Dasa, Goomer, Cielo), cover letters, analise de textos profissionais. Bloco intenso mar/2023-mar/2024.
  - **SENAC Teaching** (23 convs, secondary: job-search): processo seletivo pra professor de design grafico no SENAC. 20 convs de preparacao de aula (tipografia, psicologia de fontes, spreading activation) + 3 de dinamica e avaliacao. Tudo jan/2024, compacto.
  - **Job Search** (7 convs): entrevistas (Lenovo, Staff UX), pesquisa de empresas (Jusbrasil), workflow de candidato, aderencia a vagas.
  - **Meiuca** (3 convs, secondary: career-development): trabalho no estudio de design — PDI, alinhamento de expectativas UX/PD, estrategia concept-studio. Abr-ago/2024.

- **Personal** (parcial — 22 de 146 convs dissecadas, MOSx pendente):
  - **CLI sessions** (4 convs): Qualia Core (brainstorm plugin transcricao offline), Profile Backup (backup completo do perfil), Learning (pensamento sistemico), Disk Cleanup (limpeza de HD)
  - **AI Exploration** (3 convs, 1 com secondary trash): Psicoterapeuta virtual (so imagens DALL-E, sem user content), Exemplos de uso Projects, Memoria e Personalizacao
  - **Blog Ideas** (9 convs): planejamento de blog pessoal, epistemologia do design, perfil/dossie, Marlon of None, profundidade vs amplitude, metodos mistos + "Especialistas em generalidades" (autoetnografia, jack of all trades)
  - **Mestrado** (1 conv, secondary: research-project): projeto de pesquisa pra UnB — epistemologia SERVQUAL/KANO/QFD, gestao perceptual de valor
  - **Financeiro** (5 convs): calculos FGTS, saque aniversario, antecipacao C6 Bank
  - **MOSx** (124 convs → 4 topics): Desenvolvimento de plugins Obsidian no ChatGPT (mai/2023-nov/2024). A dissecacao revelou **3 projetos em sequencia temporal**:
    - **renderYAML** (59 convs, mai/2023-set/2024): sistema DataviewJS+Templater+MetadataMenu pra renderizar YAML, folder structure, multiSelected, CSS de layout. Projeto contínuo que evoluiu de scripts soltos pra sistema completo. Inclui teste com dados Indrive (set/2024, secondary: indrive-try). **Achado**: projeto esquecido que pode ser util hoje — sistema de renderizacao YAML com Templater+MetadataMenu.
    - **Obsidian Mirror Plugin** (35 convs, jun-ago/2024): nascimento do Mirror Plugin. A "toolbar/barra de ferramentas" era na verdade o Mirror (path nos erros: `obsidianMirrorUi/main.ts`). Inclui settings, layout, CSS banner/callout, nota espelhada.
    - **Obsidian Qualia Coding** (26 convs, jun-jul/2024): nascimento do QDA plugin. "Construir Plugin MosX QDA", text selection, coding analysis, menus. Rodava em paralelo com Mirror.
    - **Binary Managing** (1 conv, nov/2024): ideia exploratoria de plugin pra tratar arquivos binarios (PDF→nota espelhada). Conexao potencial com Qualia Coding (props YAML de binarios pra analytics).

  **Achado principal MOSx**: o projeto nativo "MOSx" do ChatGPT era na verdade a **arqueologia dos 3 plugins Obsidian** — renderYAML como precursor, depois Mirror e Qualia Coding nascendo em paralelo em jun/2024. A timeline ChatGPT complementa a timeline CLI (Claude Code/Codex, fev-mar/2026) ja mapeada nos groups Obsidian.

  **Achado**: Academics (5 convs) e Studies (~200 convs) sao o mesmo tipo de conteudo — exploracoes intelectuais no ChatGPT. Serao dissecados juntos.

### Sessao 5 continuacao (04/abr/2026): Studies + Academics (completo)

- **Studies + Academics** (275 convs → 20+ topics): O maior e mais heterogeneo bloco. Academics (5 convs) confirmado como mesmo conteudo que Studies — dissecados juntos. Topics emergentes:
  - **UX Research** (~45 convs): Hotjar, metricas (NPS, HEART, EXQUAL), saturacao, feedback tools, personas, JTBD, insights, KLM, SDT, card sort
  - **Data Governance** (16 convs, secondary: mba-data-science): bloco denso Claude.ai out-nov/2025
  - **Briefing** (15 convs): projeto nativo ChatGPT, template de pesquisa
  - **Antropologia** (10 convs): etnografia, netnografia, emico/etico, etnocentrismo, antropomorfismo
  - **Ontologia do Design** (9 convs): OOO, Graham Harman, Aristoteles, axiologia
  - **Product-Business** (8 convs): Wardley Maps, Product Discovery, Long Tail, Pareto
  - **Tech-Dev** (17 convs): Node.js, Git, R/RMarkdown, Markdown, video codecs, DBeaver
  - **Research Methods** (7 convs): benchmarking, Kano, ACH, analise diacronica, content analysis
  - **Filosofia** (9 convs): teleologia, umbanda, suicidio, simulacros, fenomeno social
  - **Livros e Resumos** (7 convs): Anthropology of Experience, Working Backwards, Amazon, Bartleby
  - **Psicologia** (6 convs): empatia, Jung, psicologia social, cognição
  - **Curiosidades** (9 convs): musica, CAPTCHA, vinil, velocimetro, capital
  - **Simulador de Mentes Sinteticas** (5 convs, project): Design Ethics with Adrian Forty + Ruined by Design
  - **Epistemologia da Ciencia** (5 convs): positivismo, qualitative research, Weber
  - **Minimalismo** (5 convs): filosofico, artistico, oriente/ocidente
  - **Cyberpunk** (3 convs): ficcao, metaverso, Brasil
  - **Mestrado** (6 convs): UFSCar Condicao Humana (4) + UFSCar IHC (1) + UnB (1 do Personal)
  - **Etica Aplicada** (2 convs): gestao de produto, bets
  - **Heatmap** (2 convs, reclassificacao cross-group)
  - **Amostragem** (1 conv, reclassificacao): sample size
  - **Basic Statistics** (1 conv, reclassificacao): Bayes
  - **Qualia Core** (1 conv, reclassificacao): transcript-analyser
  - **Decolonizacao** (1 conv)
  - **Comedia e Design** (1 conv)

### Revisao de topics (04/abr/2026, continuacao)

Apos a classificacao completa, revisao dos topics que estavam como buckets genericos:
- **UX Research** (42 convs) → quebrado em 15 topics: KLM (2), Personas (3), Design Research History (5), Behavior Analytics (1), Insights (2), Saturação (2), Feedback Tools (3), UX Metrics (8), Affordances (1), Sensemaking (1), Research Planning (3), SDT (1), Game Theory (1), Design Thinking Critique (4)
- **Curiosidades** (9 convs) → dissolvido: Produção Musical (3), Geografia (2), Livros e Resumos (1), Business Design (1), Tech-Dev (1), Design Research History (1)
- Reclassificacoes: video codecs → DaVinci Resolve, Wardley Maps → Business Design, HEART → Business Design, EXQUAL/NPS → CX, Hotjar → Hotjar (learning), Cathy O'Neil → Ética Aplicada, Matriz de Territórios → Sicredi, Card Sort → Research Methods

### Estado final — rodada 2 completa

**39 groups dissecados (38 originais + Academics como grupo separado). 146 topics no vocabulário unificado (topics + secondaries). ~533 topic assignments explicitos.** Conversas sem topic explicito herdam `topic = project_group` por default.

### Normalização do vocabulário (04-05/abr/2026)

Problema identificado: `topic` e `topic_secondary` usavam vocabulários separados — secondaries eram labels ad-hoc enquanto topics usavam nomes formais. Modelo correto: **secondary é uma relação entre topics**, ambos usam o mesmo vocabulário controlado.

Dois formatos de assignment coexistem no notebook: (1) dict literal `"uuid": "Topic"` (sessões 1-4) e (2) assignment explícito `topic_assignments["uuid"] = "Topic"` (sessão 5). Ambos produzem o mesmo dict em runtime, mas ferramentas de texto (regex) só pegam o formato 2 — causando contagens incorretas e falsos órfãos. Solução: export pra parquet.

Normalizações: 9 normalizações de nome, 6 merges de duplicatas, 11 merges no dict literal, 28 secondaries promovidos ao vocabulário. Resultado: **154 topics, 0 órfãos**.

Distribuicao por topic_type:
- **project** (180 convs, 9 topics): renderYAML, Mirror Plugin, Qualia Coding, DataLab GAS, Briefing, etc.
- **theme** (80 convs, 5 topics): CV & LinkedIn, SENAC Teaching, Job Search, Financeiro, Meiuca
- **learning** (169 convs, 33 topics): Tech-Dev, Data Governance, Research Methods, Antropologia, Ontologia do Design, Filosofia, etc.
- **exploring-ideas** (24 convs, 5 topics): Blog Ideas, AI Interaction Analysis, CLI Exploration, etc.
- **deep-dive** (10), **exploration** (10), **study** (6), **sub-project** (6), **personal** (11), **grunt-work** (4), **statistics** (1), **pkm** (1)

Topic_types emergentes: project, sub-project, micro-project, micro-session, survey-critique, statistics, research-analysis-discussions, research-analysis-methods, learning, exploring-ideas, grunt-work, deep-dive, exploration, personal, pkm, career, theme, study.

Topic_secondary values em uso: statistics, MCA, estapar, estapar MCA, Amostragem, research-plan, research-methods, research-design, heuristics-evaluation, desk-research, documentation, data-visualization, research-analysis-methods, research-analysis-discussions, business-design-research, MCA/PCA, survey-critique, sensory-analysis, grunt-work, EDA, AI-interaction, /insights, telemetry-exploration, synthetic-market-research, git-archaeologist, obsidian-qualia-coding, claude-skills, notion-projects, basic-statistics, psychology, trash, job-search, career-development, research-project, financeiro, ux-research.

### 11.1 Evolucao do modelo: topic_secondary (02/abr/2026, sessao 2)

Ao dissecar o group "Estatistica e Teoria" (59 conversas), emergiu um problema que o modelo de topics nao resolvia: conversas que pertencem a um projeto (ex: Goomer - Pesquisa de Precos) mas cujo assunto e fundamentalmente sobre um tema transversal (ex: amostragem). Classificar como topic "Goomer" perdia o tracking do tema; classificar como topic "Amostragem" perdia o vinculo ao projeto.

A solucao foi adicionar `topic_secondary` — uma coluna opcional por conversa que captura a segunda dimensao. Implementada como dict `conversation_id → secondary` no notebook, com coluna "secondary" na tabela de Registro.

Exemplos de uso:
- Goomer - Pesquisa de Precos (project) + secondary "Amostragem" — 7 conversas sobre calculo amostral no contexto do projeto Goomer
- Dasa - Pesquisa de Alertas de Risco (project) + secondary "research-plan" ou "Amostragem" — pesquisa aplicada com foco em planejamento ou metodo amostral
- Estatistica_ESPM (learning) + secondary "statistics" — aulas de estatistica no contexto do TCC
- Heatmap (deep-dive) + secondary "data-visualization" — tema transversal de visualizacao

O topic_secondary tambem foi retroativamente aplicado a groups ja dissecados (Heatmap, TCC Mercado Pet, Ernesto) para manter consistencia.

### 11.2 Sicredi: primeiro group grande e sub-projects (02/abr/2026, sessao 2)

O Sicredi (93 conversas) foi o primeiro group grande dissecado. A decomposicao revelou 5 fases distintas de um projeto de redesign de canais digitais PJ, cada uma com metodo e foco diferentes:

1. **Desk Research** (22 convs, fev-mar/2025) — cooperativismo, estrutura organizacional, canais digitais
2. **Análise Heurística** (20 convs, mar-abr/2025) — heurísticas Nielsen aplicadas a IB e app, acessibilidade
3. **Territórios de Experiência** (15 convs, abr/2025) — MCA/ACM aplicada pra construir territorios, consolidação de insights
4. **Plano de Pesquisa** (21 convs, mai/2025) — planejamento de validação, teste de conceito, briefings
5. **Portfolio Case** (16 convs, jun-set/2025) — documentação pós-projeto pra portfolio, reorganização, reflexões

Isso introduziu o topic_type **sub-project** — fases de um projeto maior que merecem tracking individual. O conceito já existia no notebook anterior como "micro-project".

A dissecacao tambem revelou conversas cross-group: o #55 "Apresentação sobre MCA" vivia em "Estatistica e Teoria" mas pertencia ao Sicredi — o topic capturou isso sem mover a conversa de project_group.

### 11.3 Bug no parser Claude Code: user messages descartadas (02/abr/2026, sessao 2)

Ao dissecar o multi-membership "Obsidian Qualia Coding, Obsidian Mirror Plugin" (162 conversas), 160 sessoes de 14/mar/2026 apareciam com 0 user messages. Investigacao do JSONL raw revelou que as user messages existiam mas tinham `content` como string direta (nao lista de blocos). O parser esperava lista e descartava strings.

**Impacto pre-fix:** 238 de 407 sessoes human_ai (58.5%) sem user messages. 10.712 mensagens perdidas.

**Fix:** 3 linhas no `src/parsers/claude_code.py` — tratar `content` string como texto valido alem de lista de blocos.

**Impacto pos-fix:** 0 sessoes sem user messages. +70 sessoes human_ai (404 → 474), msgs totais ajustadas (122.153 → 121.489 por recontagem). Pipeline re-rodado, notebooks re-renderizados. Dados curados nao afetados.

O achado tambem revelou que o multi-membership desse group estava incorreto: soft-zooming-book trabalhava em `notion-projects`, nao em Obsidian plugins. O path generico `/Users/mosx` na rodada 1 foi mapeado incorretamente. Multi-memberships baseados em paths genericos precisam de verificacao de conteudo.

### 11.4 Estatistica e Teoria: o group mais heterogeneo (02/abr/2026, sessao 2)

O group "Estatistica e Teoria" (59 conversas, todas ChatGPT + Claude.ai, dez/2022-out/2025) revelou-se o mais heterogeneo de todos. Sob o rotulo de "estatistica" viviam:

- **Projetos reais**: Goomer (Pesquisa de Precos + Pesquisa de Lojas), Dasa (Alertas de Risco + Classificacao de Pesquisas), TCC MBA, Sicredi, WEG
- **Learning**: Math for Statistics, Probability Distributions, Conjoint, Basic Statistics, Lean Analytics, Psicologia Social, Regression and Factor Analysis, Bayesian Inference, Usability Testing, UX Metrics, Kano Model, Scientific Methodology
- **Deep-dives**: Amostragem, Hotjar, Isomorphism and Mixed Methods, MCA, Small Sample UX
- **Methods**: IRaMuTeQ, Word Association Test, Multiple Response Analysis, Data Cleaning, EDA
- **Tooling**: GSheets Frequency Tables (embriao do DataLab)

25 topics em 59 conversas — media de 2.4 conversas por topic. Isso confirma que o group era um catch-all tematico, nao um projeto. A dissecacao separou conversas que pertenciam a projetos especificos (cross-group) de exploracoes intelectuais genuinas.

O topic_secondary foi essencial aqui: conversas de projeto (Goomer) que eram fundamentalmente sobre um metodo (Amostragem) precisavam de ambas dimensoes. Sem o secondary, a informacao do tema transversal se perderia.

### 11.5 Multi-memberships e catch-alls: o custo da ambiguidade (02/abr/2026, sessao 2)

A dissecacao de 4 multi-memberships e 2 catch-alls revelou padroes distintos:

**Multi-memberships (Obsidian QDA/Mirror, Estapar/GT, Sicredi/GT):**
- O mapeamento da rodada 1 juntou projetos que compartilhavam paths genericos ou tinham relacao tematica vaga
- O multi-membership "Obsidian QDA, Obsidian Mirror Plugin" (162 convs) continha 160 micro-sessions de CM6 development (todas Qualia Coding, zero Mirror), 1 sessao de notion-projects (nada a ver com Obsidian), e 1 sessao de arqueologia do Qualia
- Multi-memberships baseados em paths genericos (`/Users/mosx`) sao unreliable por definicao

**Catch-alls (CLI Exploration, Obsidian Vault Exploration):**
- "CLI Exploration" (17 convs) escondia 3 conversas do TQSA, 6 de AI Interaction Analysis (/insights), 2 de Profile Backup, 1 de Obsidian Qualia Coding (synthetic market research com 174 msgs!), e 4 sessoes trash
- A classificacao exigiu investigar o conteudo de CADA conversa — titulos como "nan" e slugs como "frolicking-herding-rabbit" nao dizem nada sobre o conteudo

**Licao:** groups com nomes genericos (Exploration, CLI, Desktop) sao os que mais escondem heterogeneidade. A dissecacao deles e mais trabalhosa mas tambem mais reveladora.

### 11.6 Evolucao tecnica do notebook (02/abr/2026, sessao 2)

O notebook ganhou mecanismos novos pra lidar com escala:

1. **Bulk population**: bloco Python que popula topic_assignments programaticamente pra groups com centenas de micro-sessions (ex: 160 sessoes CM6). Evita 160 linhas manuais no dict.
2. **Agregacao no Registro**: quando >10 conversas compartilham o mesmo topic+group, a tabela mostra 1 linha "[N sessoes agregadas]" em vez de N linhas individuais.
3. **Fallback de titulo**: sessoes sem titulo (null/nan) mostram os primeiros 60 chars da primeira user message, ou o conversation_id truncado como ultimo recurso.
4. **Secondary composto**: valores como "estapar, MCA" capturam quando uma conversa mistura projeto + metodo.
5. **Tag "trash"**: sessoes abortadas (/exit sem contexto, sessoes de 2 msgs sem conteudo) recebem secondary "trash" pra filtragem futura.

### 11.7 O ciclo de descoberta continua

O padrao observado na sessao 1 (decidir → implementar → ver → corrigir) se repetiu mas com um novo sabor: **a investigacao do conteudo revela contextos que o pesquisador nao lembrava**. "Goose Skills" parecia ruido mas era um projeto de market research de 174 msgs. "Ghost sessions" pareciam lixo mas tinham 10.7k msgs reais com bug no parser. Sessoes "/insights" pareciam descartaveis mas sao dados de AI Interaction Analysis.

A premissa "toda conversa pode ter valor real" se provou correta repetidamente. O custo de investigar e baixo; o custo de descartar sem investigar e potencialmente alto.

O fluxo esta rodando liso. 14/34 groups dissecados, 20 pendentes. Proximo passo: continuar a dissecacao, priorizando os groups grandes e heterogeneos (Club Smiles, Studies, Portfolio, My Projects).

## 12. Sessao 3 — multi-memberships complexos e genealogia (03/abr/2026)

### 12.1 "DataLab GAS, Estapar, Eduzz NPS" — o multi-membership mais rico

O group mais complexo ate agora: 39 conversas, todas ChatGPT, vindas de 2 projetos nativos ("Data Cleaning Automate Sheets" e "DataTransf Toolbox"). Periodo: jul/2023 a jun/2025 — quase 2 anos de historia.

A investigacao conversa a conversa revelou **6 topics distintos** com uma **genealogia temporal clara**:

1. **Finances C6 GAS** (9 convs, jul-ago/2023, personal + dev) — parsing de extrato bancario pessoal do Banco C6 via GAS. O usuario aprendeu Google Apps Script do zero resolvendo um problema pessoal. Funcoes de parsing de datas e numeros brasileiros. Sprint intenso de 1 semana (26/jul: 5 conversas no mesmo dia). A funcao se chamava literalmente `filtrosC6v1`.

2. **Obsidian Calendar Integration** (1 conv, nov/2023, pkm + dev) — integracao Templater + Google Calendar API. Avulsa, contexto PKM.

3. **DataLab GAS** (16 convs, jun-out/2024, project + dev) — o mesmo GAS agora aplicado profissionalmente: ferramenta pra processar dados de surveys de UX Research (Maze, Hotjar). Dropdowns dinamicos, tabulacao automatica, sidebar HTML, triggers. A habilidade adquirida com o extrato bancario foi transferida pro trabalho.

4. **Google Photos Organize** (1 conv, mai/2025, personal + dev) — ajustar metadados de datas de fotos pessoais. **Primeiro contato com Python no terminal.** 73 msgs porque foi aprendendo a rodar scripts pela primeira vez.

5. **Pre-GT Mixed Analysis** (10 convs, mai-jun/2025, exploration + GT Mixed Analysis) — exploracao metodologica usando dados antigos da Estapar como sandbox. O usuario havia trabalhado com ACM no projeto Sicredi (repositorios de pesquisa) e quis testar se os mesmos metodos se aplicavam a codigos qualitativos. Sprint de 30h sem dormir (14-15/mai): coocorrencia → cluster → MDS → ACM. Frustacao com erros de visualizacao do GPT. Depois, busca epistemologica: qualitizacao/quantitativizacao, analise fatorial, dados de segunda ordem. Este movimento *antecede e alimenta* o GT Mixed Analysis.

6. **Qualia Core** (2 convs, mai-jun/2025, project + dev) — pesquisa de bibliotecas JS pra graficos + arquitetura do framework bare metal pra transformacao de dados qualitativos.

### 12.2 O achado: genealogia de competencias

O grupo revelou um arco de desenvolvimento de competencias do usuario ao longo de 2 anos:

```
Financas pessoais (C6, GAS, jul/2023)
  → Ferramenta profissional (DataLab, GAS, jun/2024)
    → Exploracao metodologica (Mixed Methods, dados Estapar, mai/2025)
      → GT Mixed Analysis (group separado)
        → Qualia Core (framework, jun/2025)
```

Cada fase alimenta a proxima: aprender GAS com extrato bancario → aplicar GAS em surveys → aplicar metodos quanti em dados quali → fundamentar teoricamente → construir ferramenta. O multi-membership existia porque o ChatGPT agrupa por "projeto" (pasta), mas o *significado* evolui ao longo do tempo dentro da mesma pasta.

### 12.3 Novo topic_type: exploration

O Pre-GT Mixed Analysis nao se encaixava em nenhum type existente — nao era learning puro (tinha dados reais), nao era project (nao tinha entrega), nao era deep-dive (era mais amplo). `exploration` captura o carater de investigacao aberta com pratica e teoria misturadas.

### 12.4 GT Mixed Analysis — o maior group da sessao (117 convs → 4 topics)

O group "GT Mixed Analysis" e o maior dissecado ate agora: 117 conversas unicas em 3 sources (Claude.ai, ChatGPT, Claude Code), 14 projetos nativos, ~2.400 mensagens. Sprint principal de 12 dias (27/mai-7/jun/2025).

**O achado central foi a genealogia documental:** EITA.md (1/jun, germe) → MAIN.md (2/jun, construcao) → Foundations.md (5/jun, consolidacao). O Foundations.md sobreviveu como referencia permanente no GitHub, citado em 68 conversas e 6+ plataformas ao longo de 10 meses. O corte entre Pre-GT e GT ativo segue essa transicao documental — onde aparece EITA.md e anterior ao projeto; onde aparece MAIN.md/Foundations.md ja e o projeto vivo.

**Categorizacao:**
- **Pre-GT Mixed Analysis** (52 convs, exploration): 14/mai → 1/jun 23h. Soma-se as 10 do group anterior = 62 Pre-GT total
- **GT Mixed Analysis** (58 convs, deep-dive): 2/jun → mar/2026. Core do projeto + retomadas
- **Isomorphism and Mixed Methods** (3 convs): tangente jul/2025, topic ja existente do group Estatistica e Teoria
- **Obsidian Qualia Coding** (1 conv): CodeMarker apresentado ao Prof. MM, secondary GT Mixed Analysis

**Padroes observados:**
- Uso simultaneo de Claude.ai e ChatGPT no mesmo dia, com papeis diferentes (Claude.ai pra revisao/escrita, ChatGPT pra exploracoes e pesquisa)
- Projetos Claude.ai como personas especializadas (Prof. MM, MM-Researcher-Bot, GT-QQ)
- Fragmentacao temporal: 110 convs em 12 dias + 7 retomadas esparsas ao longo de 10 meses
- O MM-Researcher-Bot: 11 conversas em 6 horas buscando referencias sistematicamente — uso de AI como pesquisador bibliografico

Timeline detalhada salva em `docs/research/timeline-gt-mixed-analysis.md`.

### 12.5 Progresso atualizado

16/34 groups dissecados. Os groups "tema" (GT Mixed Analysis, Estatistica e Teoria, Heatmap, Ernesto) estao todos fechados — o GT era o ultimo pendente dessa categoria. 18 groups restantes.

### 12.6 Varredura dos groups restantes (03/abr/2026, sessao 3 cont.)

Apos o GT Mixed Analysis, a sessao continuou com uma varredura rapida dos groups monoliticos — projetos profissionais e de desenvolvimento onde todas as conversas pertencem ao mesmo topic sem necessidade de decomposicao.

**Projects profissionais (UX Research):**
- Eduzz NPS (35, project + data-analysis)
- Unimed Meiuca (22, project + ux-research)
- Caju (17, project + ux-research)
- Estapar (12, project + ux-research)
- Print Meiuca (44, project + ux-research)
- Indrive Try (64, project + ux-research)

**Smiles ecosystem:**
- Onboarding Smiles (45, project + documentation)
- Onboarding More (2, project + documentation)
- Club Smiles (45, project + data-analysis)
- TQSA + Observatorio + DeepVoC → Observatorio VoC unificado (75, project). Cadeia evolutiva: TQSA (framework Python+Quarto) → Observatorio (consolidacao) → DeepVoC (branch NLP, absorveu do WhatsApp). Cross-reference nos secondaries.

**Desenvolvimento de plugins/ferramentas:**
- Qualia Core (+transcript) (76, project + dev)
- Obsidian Qualia Coding (143, project + dev) — type mudou de micro-session pra project
- Obsidian Mirror Plugin (105, project + dev) — idem

**Outros:**
- Whatsapp Interaction (21, project + dev)
- AI Interaction Analysis (15, project) — este proprio estudo
- DataLab GAS standalone (12, project + dev) — macro-projeto completo

**Resultado final sessao 3:** 33/34 groups dissecados. 6 groups standalone pendentes: Academics (5), Dasa (88), Personal (146), Portfolio (172), Studies (195), Work and Jobs (75). Sao os grandes heterogeneos que vao exigir investigacao conversa a conversa.
