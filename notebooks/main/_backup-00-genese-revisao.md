# 00-genese — revisão incremental

Documento de trabalho pra revisar o notebook `00-genese.qmd` seção por seção. O problema diagnosticado: tabelas estão fazendo o trabalho da narrativa. O v2-draft era explícito — **queries ao vivo como evidência, não substituto da prosa**. Hoje o fluxo é query → tabela → 1-2 linhas → próxima query. Precisa inverter: **prosa narra, tabela comprova**.

---

## Fluxo

1. Proponho prosa pra **uma** seção por vez neste doc
2. Você edita inline / aprova / rejeita
3. Eu aplico no `.qmd`, renderizo, abro
4. Próximo item

---

## Checklist

- [ ] **1. Gesto 1 — Preservação** — narrar os 3 sub-episódios (clippings no gap Chrome, copypastes de dez/2025, terminal fev/2026) antes da tabela
- [ ] **2. Gesto 2 — Auto-representação** — progressão narrada nov → jan → fev → 8/mar ("Me entregue TUDO")
- [ ] **3. Gesto 3 — Comparative prompting** — incluir episódio fundador de dez/2025 (clustering WhatsApp → 4 AIs) e backup 8/mar → 5 plataformas; punchline dos 863 pares
- [ ] **4. Catalisador /insights** — costurar com post LinkedIn 25/fev ("ninguém tá falando disso") e salto "imagina se eu pudesse fazer pra TODAS"
- [ ] **5. Enquadramento Dia 2** — recuperar a hesitação ("não tenho teoria nenhuma kk me ajuda nisso") e os 3 tipos (autoethno/autotechno/autobiographical design)
- [ ] **6. Dia 3 (regressão infinita)** — expandir, é o dia do turtles-all-the-way-down, merece mais espaço
- [ ] **7. Posicionamento na literatura** — decidir onde entra no fluxo narrativo (hoje quebra o ritmo antes do insight recursivo)
- [ ] **8. Mixed Analysis / 6-abr (sessão bb1aa87c)** — seção do briefing que ainda não entrou no notebook

---

## Item 1 — Gesto 1: Preservação

### Estado atual do .qmd (linhas 46-81)

```
### Gesto 1 — Preservação

Salvar chats considerados importantes no filesystem. Na época não era
"coleta de dados" — era "não quero perder isso".

[query → tabela de 29 linhas]
```

Duas frases antes de uma tabela grande. A tabela carrega tudo.

### Proposta de prosa

Substituir o texto atual por três parágrafos — cada um narrando um dos sub-episódios que compõem a preservação. A tabela continua no final, como evidência.

---

**Parágrafo 1 — os clippings (mai-nov/2025):**

> Em maio de 2025 o pesquisador começou a usar uma extensão do Obsidian pra salvar chats de AI como arquivos Markdown no cofre pessoal. Entre maio e novembro, foram 21 clippings — e 18 deles eram do ChatGPT. Só retroativamente, quando o pipeline foi montado, é que se percebeu o motivo: a extensão Chrome usada pra exportar o ChatGPT tinha um gap de jul-set/2025, e os clippings cobriram exatamente esse período. Na época era só "quero guardar essa conversa". No dataset, viraram a única evidência desse intervalo.

**Parágrafo 2 — os copypastes (dez/2025):**

> Em dezembro, um episódio diferente: o pesquisador colou o mesmo prompt sobre clustering de dados do WhatsApp em quatro AIs diferentes — Claude, ChatGPT, Gemini (duas contas) e Qwen — e salvou as respostas em cinco arquivos de texto bruto no filesystem. Não tinha nome pra isso ainda. Três meses depois, seria detectado pelo pipeline como um dos 10 padrões analíticos do projeto: *comparative prompting*.

**Parágrafo 3 — o terminal (fev/2026):**

> Em fevereiro de 2026, três sessões do Claude Code no terminal foram salvas manualmente como `.txt` — o JSONL original dessas sessões seria perdido antes do pipeline conseguir copiá-las. Sem esses saves, as primeiras sessões do projeto estariam ausentes da própria base que estuda o projeto.

**Fechamento antes da tabela:**

> Os três sub-episódios compartilham um mesmo gesto mas com motivações diferentes — curiosidade, comparação, backup contra perda. Retroativamente viraram os **Manual Saves** do pipeline (29 conversas, 3 formatos). O que estava sendo salvo, na época, não era "dado" — era o que parecia importante demais pra deixar sumir.

**Depois: a tabela atual** (mantida, como evidência dos saves ordenados por data).

---

### Sua vez

Edite aqui embaixo (ou em cima, inline) o que você quer diferente:

- Tom tá bom? ou pesado/leve demais?
- Algum fato errado?
- Quer adicionar/cortar algum parágrafo?
- Título da subseção pode mudar?

[esperando feedback]

---

## Próximos itens (2-8)

Vão ser preenchidos um por vez, depois do 1 estar aprovado e aplicado.
