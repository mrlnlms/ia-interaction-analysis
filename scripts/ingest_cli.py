"""[DEPRECATED 2026-05-04] Ingestao incremental de dados CLI no pai.

ESTE SCRIPT NAO DEVE MAIS SER USADO. Pipeline CLI (claude_code, codex,
gemini_cli) migrou pro projeto irmao em
~/Desktop/multi-ai-session-data-extractor/, que e a casa canonica dos
dados (raw/merged/processed/unified versionados via DVC).

Pra capturar/parsear sessoes CLI:
  cd ~/Desktop/multi-ai-session-data-extractor
  .venv/bin/python scripts/cli-copy.py --source claude_code   # ou codex / gemini_cli
  .venv/bin/python scripts/<source>-parse.py
  .venv/bin/dvc add data/raw data/merged data/processed data/unified ...
  .venv/bin/dvc push

Pra atualizar o pai com os novos canonicos:
  cd ~/Desktop/AI\\ Interaction\\ Analysis
  .venv/bin/dvc update data/processed.dvc data/unified.dvc

`data/unified/` e `data/processed/` no pai sao agora **read-only imports**
do filho. Rodar este script vai falhar (DVC bloqueia escrita em paths
import-tracked) ou produzir estado inconsistente.

Detalhes em CLAUDE.md (secao DVC) e docs/dvc-runbook.md.

---
Conteudo original (deixado por ora pra referencia historica):

Executa em 1 comando:
  1. copy_cli_data (incremental, live → data/raw/)
  2. Parsers CLI rodam APENAS nos arquivos novos/atualizados
  3. upsert_unified no data/unified/ (write-once por conversation_id, escrita atomica)
  4. Regenera data/curated/pending_categorization.csv
  5. Imprime resumo

Guardrails:
- Nunca sobrescreve data/curated/<4 parquets curados>, so pending_categorization.csv
- Escrita atomica no unified: falha no meio nao corrompe estado anterior
- Fontes web (claude_ai, chatgpt, etc) nao sao tocadas
"""

import sys

print(
    "ERRO: scripts/ingest_cli.py foi DEPRECADO em 2026-05-04.\n"
    "Pipeline CLI rodou pro projeto irmao "
    "(~/Desktop/multi-ai-session-data-extractor/).\n"
    "Veja docstring no topo deste arquivo ou CLAUDE.md (secao DVC).",
    file=sys.stderr,
)
sys.exit(2)

import logging
from datetime import datetime
from pathlib import Path

import pandas as pd

from scripts.copy_cli_data import copy_cli_data
from src.merge import upsert_unified
from src.parsers.claude_code import ClaudeCodeParser
from src.parsers.codex import CodexParser
from src.parsers.gemini_cli import GeminiCLIParser

logging.basicConfig(level=logging.INFO, format="%(message)s")
logger = logging.getLogger(__name__)

PROJECT_ROOT = Path(__file__).resolve().parent.parent
UNIFIED = PROJECT_ROOT / "data/unified"
CURATED = PROJECT_ROOT / "data/curated"

PARSERS: dict[str, type] = {
    "claude_code": ClaudeCodeParser,
    "codex": CodexParser,
    "gemini_cli": GeminiCLIParser,
}


def parse_incremental(copy_result: dict[str, dict[str, list[Path]]]) -> dict[str, pd.DataFrame]:
    """Roda parsers apenas nos arquivos novos/atualizados. Agrega os 3 em DataFrames unicos."""
    aggregated: dict[str, list[pd.DataFrame]] = {
        "conversations": [],
        "messages": [],
        "events": [],
    }

    for source, paths in copy_result.items():
        files = paths["new"] + paths["updated"]
        if not files:
            continue

        parser_cls = PARSERS[source]
        parser = parser_cls()
        parser.parse_files(files)

        aggregated["conversations"].append(parser.conversations_df())
        aggregated["messages"].append(parser.messages_df())
        aggregated["events"].append(parser.events_df())

    return {
        k: pd.concat(v, ignore_index=True) if v else pd.DataFrame()
        for k, v in aggregated.items()
    }


def regenerate_pending_csv() -> int:
    """Regenera data/curated/pending_categorization.csv. Retorna count de conversas pendentes."""
    from src.db import DuckDBManager

    enriched_path = CURATED / "enriched_projects.parquet"
    if not enriched_path.exists():
        logger.warning("  enriched_projects.parquet nao existe — pulando regeneracao de pending")
        return 0

    CURATED.mkdir(parents=True, exist_ok=True)

    db = DuckDBManager(str(UNIFIED))
    enriched = pd.read_parquet(enriched_path)
    enriched_ids = set(enriched["conversation_id"].unique())

    convs = db.query("""
        SELECT conversation_id, source, title, created_at,
               message_count, interaction_type
        FROM conversations
        WHERE source IN ('claude_code','codex','gemini_cli')
        ORDER BY created_at DESC
    """)
    pending = convs[~convs["conversation_id"].isin(enriched_ids)]
    pending.to_csv(CURATED / "pending_categorization.csv", index=False)
    db.close()
    return len(pending)


def print_summary(copy_result: dict, pending_count: int) -> None:
    """Imprime o quadro resumo formatado."""
    now = datetime.now().strftime("%Y-%m-%d %H:%M")

    print()
    print("=" * 50)
    print(f"  Ingestao CLI — {now}")
    print("=" * 50)
    print()

    labels = {
        "claude_code": "Claude Code",
        "codex":       "Codex      ",
        "gemini_cli":  "Gemini CLI ",
    }
    for src in ["claude_code", "codex", "gemini_cli"]:
        n_new = len(copy_result[src]["new"])
        n_upd = len(copy_result[src]["updated"])
        if n_new == 0 and n_upd == 0:
            line = f"  {labels[src]}: sem mudancas"
        else:
            parts = []
            if n_new:
                parts.append(f"+{n_new} novos")
            if n_upd:
                parts.append(f"{n_upd} retomados")
            line = f"  {labels[src]}: {', '.join(parts)}"
        print(line)

    print()
    print(f"  Fila de categorizacao: {pending_count} conversas sem project_group")
    print("=" * 50)
    print()


def main():
    logger.info("Copiando dados CLI...")
    copy_result = copy_cli_data()

    total_files = sum(
        len(copy_result[s]["new"]) + len(copy_result[s]["updated"])
        for s in copy_result
    )

    if total_files > 0:
        logger.info(f"Parseando {total_files} arquivos incrementais...")
        new_dfs = parse_incremental(copy_result)

        logger.info("Upsert no unified...")
        upsert_unified(UNIFIED, new_dfs)
    else:
        logger.info("Nada novo pra processar.")

    logger.info("Regenerando fila de categorizacao...")
    pending_count = regenerate_pending_csv()

    print_summary(copy_result, pending_count)


if __name__ == "__main__":
    main()

    # Backup DVC + push pro Google Drive (docs/dvc-runbook.md)
    import subprocess
    subprocess.run(["bash", str(Path(__file__).parent / "backup_to_dvc.sh")], check=False)
