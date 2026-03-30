"""Copia incremental de dados CLI pra data/raw/ (snapshot acumulativo).

Regras:
- Copia arquivos novos (nao existem no destino)
- Atualiza arquivos modificados (mtime origem > mtime destino)
- NUNCA deleta do destino — dados arquivados pelo usuario permanecem
"""

import shutil
import logging
from pathlib import Path

logging.basicConfig(level=logging.INFO, format="%(message)s")
logger = logging.getLogger(__name__)

PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW = PROJECT_ROOT / "data/raw"


def _sync_tree(src: Path, dst: Path, glob_pattern: str = "**/*") -> tuple[int, int]:
    """Copia arquivos novos/modificados de src pra dst. Retorna (novos, atualizados)."""
    new, updated = 0, 0
    dst.mkdir(parents=True, exist_ok=True)
    for src_file in src.glob(glob_pattern):
        if not src_file.is_file():
            continue
        rel = src_file.relative_to(src)
        dst_file = dst / rel
        dst_file.parent.mkdir(parents=True, exist_ok=True)
        if not dst_file.exists():
            shutil.copy2(src_file, dst_file)
            new += 1
        elif src_file.stat().st_mtime > dst_file.stat().st_mtime:
            shutil.copy2(src_file, dst_file)
            updated += 1
    return new, updated


def copy_cli_data():
    # Gemini CLI: tudo de ~/.gemini/tmp/
    src = Path.home() / ".gemini" / "tmp"
    if src.exists():
        new, upd = _sync_tree(src, RAW / "Gemini CLI Data")
        logger.info(f"  Gemini CLI: {new} novos, {upd} atualizados")
    else:
        logger.warning(f"  Gemini CLI: fonte nao encontrada em {src}")

    # Codex: tudo de ~/.codex/sessions/
    src = Path.home() / ".codex" / "sessions"
    if src.exists():
        new, upd = _sync_tree(src, RAW / "Codex Data")
        logger.info(f"  Codex: {new} novos, {upd} atualizados")
    else:
        logger.warning(f"  Codex: fonte nao encontrada em {src}")

    # Claude Code: *.jsonl na raiz + {session}/subagents/*.jsonl (sem tool-results/)
    src = Path.home() / ".claude" / "projects"
    if src.exists():
        dst = RAW / "Claude Code Data"
        dst.mkdir(parents=True, exist_ok=True)
        new, updated = 0, 0
        for project_dir in src.iterdir():
            if not project_dir.is_dir():
                continue
            dst_project = dst / project_dir.name
            dst_project.mkdir(parents=True, exist_ok=True)
            # Sessoes principais
            for jsonl_file in project_dir.glob("*.jsonl"):
                dst_file = dst_project / jsonl_file.name
                if not dst_file.exists():
                    shutil.copy2(jsonl_file, dst_file)
                    new += 1
                elif jsonl_file.stat().st_mtime > dst_file.stat().st_mtime:
                    shutil.copy2(jsonl_file, dst_file)
                    updated += 1
            # Subagents
            for sub_file in project_dir.glob("*/subagents/*.jsonl"):
                rel = sub_file.relative_to(project_dir)
                dst_file = dst_project / rel
                dst_file.parent.mkdir(parents=True, exist_ok=True)
                if not dst_file.exists():
                    shutil.copy2(sub_file, dst_file)
                    new += 1
                elif sub_file.stat().st_mtime > dst_file.stat().st_mtime:
                    shutil.copy2(sub_file, dst_file)
                    updated += 1
        logger.info(f"  Claude Code: {new} novos, {updated} atualizados")
    else:
        logger.warning(f"  Claude Code: fonte nao encontrada em {src}")


if __name__ == "__main__":
    logger.info("Copiando dados CLI pra data/raw/ (incremental)...")
    copy_cli_data()
    logger.info("Done!")
