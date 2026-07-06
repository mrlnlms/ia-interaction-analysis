Ok, entao pra backlinks a questao é diferente do title/props. Backlinks depende de:
  1. O Obsidian ter backlinks habilitados (core plugin)
  2. A nota ter ou nao mencoes/links apontando pra ela

  Mas o .embedded-backlinks pode ou nao existir no DOM (diferente de .inline-title que sempre existe). Vou verificar:

⏺ Read 1 file (ctrl+o to expand)

⏺ A situacao atual dos backlinks:

  - above-backlinks / below-backlinks → fallback bottom (CM6)
  - below-backlinks ja tem fallback extra pra .cm-sizer (appendChild) quando .embedded-backlinks nao existe
  - Nao tem isDomTargetVisible pra backlinks — porque nao tem um setting simples tipo ON/OFF no app.json (é um core plugin que se desabilita em outra tela)

  Pensando nos cenarios de teste que faz sentido validar com debug.log:

  ┌──────────────────────────────────────────┬───────────────────────────────────┬─────────────────────────────────────────────────────────────┐
  │                 Cenario                  │               Nota                │                          Esperado                           │
  ├──────────────────────────────────────────┼───────────────────────────────────┼─────────────────────────────────────────────────────────────┤
  │ Backlinks ON + nota com mencoes          │ pos-above-backlinks.md            │ DOM injection                                               │
  ├──────────────────────────────────────────┼───────────────────────────────────┼─────────────────────────────────────────────────────────────┤
  │ Backlinks ON + nota sem mencoes          │ eq-above-backlinks-sem-mencoes.md │ DOM injection (backlinks section existe mesmo sem mencoes?) │
  ├──────────────────────────────────────────┼───────────────────────────────────┼─────────────────────────────────────────────────────────────┤
  │ Backlinks OFF (core plugin desabilitado) │ qualquer nota com above-backlinks │ fallback → CM6 bottom                                       │
  ├──────────────────────────────────────────┼───────────────────────────────────┼─────────────────────────────────────────────────────────────┤
  │ below-backlinks sem .embedded-backlinks  │ fallback-no-backlinks.md          │ fallback → .cm-sizer appendChild ou CM6 bottom              │
  └──────────────────────────────────────────┴───────────────────────────────────┴─────────────────────────────────────────────────────────────┘

  A duvida principal que precisa do diagnostic: o .embedded-backlinks existe no DOM quando o core plugin Backlinks ta ON mas a nota nao tem mencoes? Isso determina se precisa de tratamento similar ao inline
  title.