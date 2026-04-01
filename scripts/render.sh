#!/bin/bash
# Renderiza todos os .qmd de uma pasta e abre no navegador.
# Uso: ./scripts/render.sh notebooks/eda
#       ./scripts/render.sh notebooks/eda/08-eda-unified.qmd  (arquivo unico)

set -e

if [ -z "$1" ]; then
    echo "Uso: $0 <pasta-ou-arquivo.qmd>"
    echo ""
    echo "Exemplos:"
    echo "  $0 notebooks/eda"
    echo "  $0 notebooks/qualitizing/10-arqueologia-tematica.qmd"
    exit 1
fi

TARGET="$1"
HTMLS=()

if [ -d "$TARGET" ]; then
    FILES=$(find "$TARGET" -name "*.qmd" ! -name "_*" | sort)
    if [ -z "$FILES" ]; then
        echo "Nenhum .qmd encontrado em $TARGET"
        exit 1
    fi
    echo "Renderizando $(echo "$FILES" | wc -l | tr -d ' ') notebooks em $TARGET..."
    for f in $FILES; do
        echo "  → $f"
        quarto render "$f" --quiet
        HTMLS+=("${f%.qmd}.html")
    done
elif [ -f "$TARGET" ]; then
    echo "  → $TARGET"
    quarto render "$TARGET" --quiet
    HTMLS+=("${TARGET%.qmd}.html")
else
    echo "Nao encontrado: $TARGET"
    exit 1
fi

echo ""
echo "Abrindo no navegador..."
for h in "${HTMLS[@]}"; do
    open "$h"
done

echo "Pronto. ${#HTMLS[@]} arquivo(s) renderizado(s)."
