"""Executa E3_consultas.sql e grava os resultados. Uso: python E3/executa_e3.py (requer duckdb)."""
import os
from pathlib import Path
import duckdb

os.chdir(Path(__file__).resolve().parents[1])
con = duckdb.connect()
con.execute(Path("E3/E3_consultas.sql").read_text(encoding="utf-8"))
erros = con.execute("SELECT count(*) FROM q_conferencia WHERE situacao <> 'ok'").fetchone()[0]
print("Conferência com a E2:", "ok" if erros == 0 else f"{erros} divergência(s)")
raise SystemExit(erros > 0)
