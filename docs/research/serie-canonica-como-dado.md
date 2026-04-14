# A serie canonica como dado metodologico

Os quatro storylines canonicos em `notebooks/main/` — `00-genese-storyline.md`, `01-padronizacao-storyline.md`, `02-categorizacao-storyline.md`, `03-metodologia-storyline.md` — nao sao paratexto do projeto. Sao ao mesmo tempo **documentacao do metodo** e **instancia do metodo**. Este doc declara essa inversao como parte da contribuicao metodologica.

---

## 1. A operacao recursiva

Os quatro storylines foram produzidos pelo mesmo sistema cognitivo distribuido que eles descrevem: humano (Marlon) + AI (Claude Opus) + filesystem (dataset em DuckDB, git log, memory persistente, docs em `docs/research/`).

Cada um deles opera em um modo recursivo especifico:

- **00-genese** reconstruiu como o projeto nasceu, usando o dataset que existe porque o projeto nasceu. O momento descrito (26/mar 14h26, `/init`) e capturado pelo proprio pipeline que aquele `/init` criou.

- **01-padronizacao** reconstruiu como o pipeline foi construido, usando dados padronizados pelo pipeline. Cada refinamento de schema, cada parser implementado, cada fix estrutural aparece como citacao literal do corpus que aquele schema armazena.

- **02-categorizacao** reconstruiu como a taxonomia foi criada, categorizando conversas que contem a propria discussao sobre como categorizar. A granularidade assimetrica foi aplicada retroativamente a todo o dataset, incluindo as conversas onde ela foi inventada.

- **03-metodologia** consolidou o metodo, usando como fonte primaria os outros tres canonicos e os documentos externos (GT Mixed Analysis) que foram produzidos dentro do escopo deste mesmo dataset.

---

## 2. Por que isso nao e paratexto

Paratexto (Genette) e o que envolve um texto — prefacio, notas, glossario. O paratexto comenta ou contextualiza o texto principal, mas nao e o dado sobre o qual a pesquisa opera.

Os storylines canonicos nao operam nesse registro. Eles sao:

### 2.1 Evidencia empirica da sobreposicao de 4 camadas autoetnograficas

A fundamentacao teorica (secao 1.4) identifica quatro camadas autoetnograficas sobrepostas neste projeto: autoethnography classica, autobiographical design, autotechnography, meta-autoetnografia. Os storylines sao **prova** dessa sobreposicao, nao descricao dela:

- Trazem citacoes literais do pesquisador (autoethnography)
- Referenciam o Qualia Coding e outros artefatos construidos pelo proprio pesquisador (autobiographical design)
- Documentam como as AIs co-produziram decisoes intelectuais ao longo do processo (autotechnography)
- Foram produzidos em co-ativacao humano-AI sobre o proprio dataset (meta-autoetnografia)

### 2.2 Dado empirico da viabilidade do metodo

A Pergunta B da fundamentacao (secao 5.2) pergunta sobre contribuicao metodologica. Os storylines demonstram que o metodo funciona **porque eles existem** — nao so falam sobre ele.

Se a reconstrucao narrativa via co-ativacao humano-AI nao fosse viavel, os storylines nao existiriam. O fato de existirem, com ~1.700 linhas de narrativa em 1a pessoa tecida a partir de milhares de citacoes literais de milhares de conversas, e evidencia de que o metodo produz resultado.

### 2.3 Caso de estudo da propria taxonomia epistemologica

Em `framework-analitico.md` (secao 5), a posicao declarada e *"espelho e feature"*. Os storylines sao casos concretos disso. Eles sao **espelho deliberado** da trajetoria intelectual do pesquisador — nao tentam ser janela objetiva, e a recusa dessa objetividade e parte do metodo.

Qualquer analise futura dos storylines teria que tratar eles como dado autoetnografico, nao como metadocumentacao. Sao auto-relato consciente, com datas, citacoes e rastros verificaveis.

---

## 3. Implicacoes metodologicas

### 3.1 Para reprodutibilidade

A discussao de reprodutibilidade do `fundamentacao-teorica.md` secao 4.4 (cinco camadas de natureza distinta) se aplica tambem aos storylines:

- Outro pesquisador com acesso ao mesmo dataset produziria **outro conjunto de storylines**, nao os mesmos
- As decisoes narrativas (que citacoes incluir, que episodios enfatizar, que framings adotar) sao decisoes qualitativas
- Isso nao e falha — e o reconhecimento de que meta-autoetnografia e uma operacao interpretativa, nao mecanica

### 3.2 Para validade

Os storylines sao validos na medida em que:

1. Cada citacao literal pode ser verificada contra o dataset (ver instrucoes de query em `docs/research/timezone-fix-historico.md`)
2. Cada commit referenciado existe no git log
3. Cada artefato mencionado (parquet, notebook, doc) existe no filesystem
4. As decisoes narrativas de articulacao sao declaradas como tal ("aqui separei bloco X porque..." em vez de apresentadas como auto-evidentes)

### 3.3 Para a relacao com a literatura

A maioria dos estudos autoetnograficos de uso de AI analisa uma sessao isolada, um periodo curto (3-4 semanas), uma plataforma. Este projeto produz narrativa de ~3.3 anos cruzando 10 plataformas, reconstruida a partir de dados pre-existentes recuperados programaticamente.

O review de Kaltenhauser, Stefanidi & Schoning (CHI 2024, 31 papers) nao cobre esse formato de reconstrucao. Os storylines sao a materializacao do gap — nao apenas identificam o gap, ocupam ele.

---

## 4. Relacao com os outros docs

Este doc nao substitui nenhum outro. Ele **declara** uma leitura dos canonicos que ja existem:

- Nao muda o conteudo dos quatro storylines
- Nao adiciona seccoes dentro deles
- Adiciona uma camada externa de interpretacao: que eles devem ser lidos como dado autoetnografico, nao como paratexto

Quando um pesquisador externo (ou o proprio autor em re-leitura futura) encontrar os canonicos em `notebooks/main/`, este doc aponta como abordar:

- Ler como narrativa autoetnografica em 1a pessoa (conteudo declarado)
- Ler como evidencia da sobreposicao de 4 camadas (implicacao metodologica declarada aqui)
- Ler como caso empirico do metodo meta-autoetnografico (contribuicao declarada aqui)

---

## 5. Proximo passo

Os canonicos 00-03 estao completos (14/abr/2026). O **04-analise-storyline.md** ainda nao existe. Quando existir, ele sera:

- Mais um storyline canonico (coerente com os anteriores)
- E, simultaneamente, **a primeira analise em que a distincao espelho/janela sera aplicada explicitamente** ao dataset (executando o callout 6.3 do `03-metodologia-storyline.md`)

Isso cria uma nova camada recursiva: o 04 vai analisar o dataset onde estao as conversas que produziram o 04. A cada nova camada, o argumento de `serie-canonica-como-dado.md` se fortalece — nao e possivel separar metodo de objeto quando a operacao e auto-referencial por construcao.

---

*Doc criado em 14/abr/2026 como execucao do callout 6.7 do `03-metodologia-storyline.md`.*
