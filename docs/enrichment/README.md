# Enrichment — campos derivados sobre a base unificada

Documentacao de cada campo derivado: o que e, como foi descoberto no EDA, como funciona a logica, limitacoes, e status de produtizacao.

## Principio

Campos de enrichment rodam sobre `data/unified/` sem mudar parsers. Dois tipos:

- **Algoritmico**: deterministico, recalculavel, pode rodar no pipeline (pos-merge)
- **Curado**: decisao humana, persiste em `data/curated/`, nunca sobrescrito

## Campos

| Campo | Tipo | Status | Doc |
|---|---|---|---|
| episode_id | algoritmico | EDA feito (notebook 08), produtizacao pendente | [episode_id.md](episode_id.md) |
| topic_id | curado | conceitual, nao implementado | pendente |
| project (606 convs Claude.ai) | curado | CSV de candidatos gerado | pendente |

## Fluxo de produtizacao

1. Explorar no notebook (EDA) → documentar achado
2. Formalizar logica neste diretorio (input, output, parametros, limitacoes)
3. Implementar como script/funcao em `src/features/`
4. Integrar no pipeline (pos-merge) ou em `data/curated/`
5. Testar
