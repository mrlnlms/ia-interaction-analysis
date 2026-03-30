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
