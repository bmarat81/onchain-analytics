"""
Project 1, step 3 — load the cleaned CSV into SQLite so the same metrics can be
computed with SQL instead of Python.

Run:  python scripts/03_load_sqlite.py   (from the project folder)
"""

import csv
import sqlite3
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = PROJECT_DIR / "data" / "defillama_top20.csv"
DB_FILE = PROJECT_DIR / "data" / "defillama.sqlite"

SCHEMA = """
DROP TABLE IF EXISTS protocols;
CREATE TABLE protocols (
    name       TEXT,
    symbol     TEXT,
    category   TEXT,
    chains     TEXT,
    tvl        REAL,
    change_1h  REAL,
    change_1d  REAL,
    change_7d  REAL,
    mcap       REAL
);
"""

COLUMNS = [
    "name",
    "symbol",
    "category",
    "chains",
    "tvl",
    "change_1h",
    "change_1d",
    "change_7d",
    "mcap",
]


def to_float(value):
    if value is None or value == "":
        return None
    try:
        return float(value)
    except ValueError:
        return None


def load():
    if not DATA_FILE.exists():
        raise SystemExit(
            "No CSV yet. Run first:  python scripts/01_fetch_defillama.py"
        )

    with DATA_FILE.open(encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        rows = []
        for row in reader:
            rows.append(
                (
                    row["name"],
                    row["symbol"],
                    row["category"],
                    row["chains"],
                    to_float(row["tvl"]),
                    to_float(row["change_1h"]),
                    to_float(row["change_1d"]),
                    to_float(row["change_7d"]),
                    to_float(row["mcap"]),
                )
            )

    DB_FILE.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(DB_FILE)
    try:
        connection.executescript(SCHEMA)
        connection.executemany(
            "INSERT INTO protocols VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)", rows
        )
        connection.commit()
    finally:
        connection.close()

    print(f"Loaded {len(rows)} rows into {DB_FILE}")
    print("Now run the queries in sql/02_analysis.sql")


if __name__ == "__main__":
    load()
