# src/db.py
"""Camada de consulta DuckDB sobre parquets unificados."""

from pathlib import Path

import duckdb
import pandas as pd


class DuckDBManager:
    """Gerencia conexao DuckDB e registra parquets como tabelas virtuais."""

    def __init__(self, unified_dir: Path):
        self.unified_dir = Path(unified_dir)
        self.conn = duckdb.connect()
        self._register_parquets()

    def _register_parquets(self) -> None:
        """Registra cada .parquet no diretorio como uma view."""
        for parquet_file in self.unified_dir.glob("*.parquet"):
            table_name = parquet_file.stem
            safe_path = str(parquet_file).replace("'", "''")
            self.conn.execute(
                f"CREATE OR REPLACE VIEW \"{table_name}\" AS SELECT * FROM read_parquet('{safe_path}')"
            )
        self._register_legacy_aliases()

    def _register_legacy_aliases(self) -> None:
        # Schema canonico do filho usa tool_events/source_guides; qmds antigos
        # do pai referenciam events/guides/conversation_projects. Aliases mantem
        # qmds rodando sem refator ate migracao gradual.
        if "tool_events" in self.tables():
            self.conn.execute(
                "CREATE OR REPLACE VIEW events AS SELECT * FROM tool_events"
            )
        if "source_guides" in self.tables():
            self.conn.execute(
                """
                CREATE OR REPLACE VIEW guides AS
                SELECT
                    conversation_id,
                    STRING_AGG(summary, '\n') AS guide_summary,
                    COUNT(*) AS source_count,
                    STRING_AGG(source, ',') AS source_names
                FROM source_guides
                GROUP BY conversation_id
                """
            )
        curated_projects = self.unified_dir.parent / "curated" / "enriched_projects.parquet"
        if curated_projects.exists():
            safe = str(curated_projects).replace("'", "''")
            self.conn.execute(
                f"""
                CREATE OR REPLACE VIEW conversation_projects AS
                SELECT
                    conversation_id,
                    project_group AS project_tag,
                    method AS tagged_by,
                    NULL AS confidence
                FROM read_parquet('{safe}')
                """
            )

    def __enter__(self):
        return self

    def __exit__(self, *args):
        self.close()

    def query(self, sql: str) -> pd.DataFrame:
        """Executa SQL e retorna DataFrame.

        NOTA: aceita SQL cru — usar apenas com input confiavel (notebooks, scripts).
        """
        return self.conn.execute(sql).fetchdf()

    def tables(self) -> list[str]:
        """Lista tabelas/views disponiveis."""
        result = self.conn.execute("SHOW TABLES").fetchdf()
        return result["name"].tolist()

    def close(self) -> None:
        self.conn.close()
