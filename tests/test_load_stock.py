"""Tests for scripts/load_stock_to_sqlite.py and the Day 5 queries.

Every test builds its own database in a temporary folder, so the real
database/stockpilot.db is never touched. Simulated data only.
"""

import sqlite3
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import load_stock_to_sqlite as loader  # noqa: E402

CLEAN = ROOT / "data" / "sample" / "day03_stock_sample.csv"
PLANTED = ROOT / "data" / "sample" / "day04_planted_problems.csv"
QUERIES = ROOT / "database" / "queries" / "day05_first_queries.sql"


@pytest.fixture
def database(tmp_path, monkeypatch):
    """Point the script at a temporary database file."""
    path = tmp_path / "test.db"
    monkeypatch.setattr(loader, "DATABASE_FILE", str(path))
    return path


def run_loader(monkeypatch, csv_path):
    monkeypatch.setattr(sys, "argv", ["load_stock_to_sqlite.py", str(csv_path)])
    loader.main()


def fetch(path, sql):
    connection = sqlite3.connect(path)
    try:
        return connection.execute(sql).fetchall()
    finally:
        connection.close()


def test_clean_file_loads_every_row(database, monkeypatch):
    run_loader(monkeypatch, CLEAN)
    assert fetch(database, "SELECT COUNT(*) FROM stock_snapshot;") == [(20,)]


def test_running_twice_does_not_double_the_rows(database, monkeypatch):
    run_loader(monkeypatch, CLEAN)
    run_loader(monkeypatch, CLEAN)
    assert fetch(database, "SELECT COUNT(*) FROM stock_snapshot;") == [(20,)]


def test_planted_file_is_refused_and_saves_no_rows(database, monkeypatch, capsys):
    with pytest.raises(SystemExit) as stopped:
        run_loader(monkeypatch, PLANTED)
    assert stopped.value.code == 1
    assert "NOT NULL constraint failed: stock_snapshot.unit_cost" in capsys.readouterr().out
    assert fetch(database, "SELECT COUNT(*) FROM stock_snapshot;") == [(0,)]


def test_the_eight_queries_return_the_expected_results(database, monkeypatch):
    run_loader(monkeypatch, CLEAN)
    lines = QUERIES.read_text(encoding="utf-8").splitlines()
    sql = "\n".join(line for line in lines if not line.startswith("--"))
    queries = [part for part in sql.split(";") if part.strip()]
    results = [fetch(database, query) for query in queries]

    assert [len(rows) for rows in results] == [1, 1, 1, 1, 8, 4, 4, 1]
    assert [results[i][0][0] for i in range(4)] == [20, 3, 1, 555]
    assert results[4][0][0] == "SKU0013"
    assert results[5][0][0] == "SKU0006"
    assert [row[0] for row in results[6]] == ["SKU0018", "SKU0019", "SKU0020", "SKU0017"]
    assert results[7][0][0] == pytest.approx(9111.4)
