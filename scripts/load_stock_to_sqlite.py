"""Day 5 build: load a stock CSV file into a SQLite database.

What it does:
    1. Reads the stock CSV file with pandas.
    2. Builds an empty table called stock_snapshot, with types and rules.
    3. Writes every row of the CSV into that table.
    4. Counts the rows in the table and compares the count with the CSV.

The table is dropped and built again on every run, so running the script twice
gives the same result and never loads the same rows twice.

How to run (from the project folder, with .venv active):
    python scripts\\load_stock_to_sqlite.py
    python scripts\\load_stock_to_sqlite.py data\\sample\\day03_stock_sample.csv

The database file (database/stockpilot.db) is ignored by Git. Simulated data only.
"""

import sqlite3
import sys
from pathlib import Path

import pandas as pd

DEFAULT_FILE = "data/sample/day03_stock_sample.csv"
DATABASE_FILE = "database/stockpilot.db"
TABLE_NAME = "stock_snapshot"

# The table design. One row = one SKU in one branch (the grain of the file),
# so the primary key is the pair sku_id + branch_id, not sku_id alone.
# STRICT makes SQLite refuse a value of the wrong type.
CREATE_TABLE_SQL = """
CREATE TABLE stock_snapshot (
    sku_id           TEXT    NOT NULL,
    product_name     TEXT    NOT NULL,
    category         TEXT    NOT NULL,
    branch_id        TEXT    NOT NULL,
    on_hand_units    INTEGER NOT NULL,
    unit_cost        REAL    NOT NULL,
    avg_daily_demand REAL    NOT NULL,
    PRIMARY KEY (sku_id, branch_id)
) STRICT;
"""


def read_stock_file(path):
    """Read the CSV file into a DataFrame (a sheet in memory)."""
    return pd.read_csv(path)


def build_table(connection):
    """Drop the old table if there is one, then build it empty."""
    connection.execute(f"DROP TABLE IF EXISTS {TABLE_NAME};")
    connection.execute(CREATE_TABLE_SQL)


def load_rows(connection, stock):
    """Write every row of the DataFrame into the table.

    if_exists="append" means: add rows to the table we just built,
    do not replace our table design with one pandas guesses.
    """
    stock.to_sql(TABLE_NAME, connection, if_exists="append", index=False)


def count_rows(connection):
    """Ask the database how many rows the table holds."""
    result = connection.execute(f"SELECT COUNT(*) FROM {TABLE_NAME};")
    return result.fetchone()[0]


def main():
    csv_path = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_FILE

    stock = read_stock_file(csv_path)
    print("Rows in CSV file:      ", len(stock))

    Path(DATABASE_FILE).parent.mkdir(exist_ok=True)
    connection = sqlite3.connect(DATABASE_FILE)
    try:
        build_table(connection)
        load_rows(connection, stock)
        connection.commit()
        loaded = count_rows(connection)
    except pd.errors.DatabaseError as error:
        # The table refused a row. No rows are saved, and the reason is shown.
        print("Load stopped. The table refused a row:", error.__cause__)
        print("No rows were saved. Fix the file, or profile it first with scripts\\profile_stock.py.")
        sys.exit(1)
    finally:
        connection.close()

    print("Rows in database table:", loaded)
    if loaded == len(stock):
        print("Check passed: every CSV row is in the table.")
    else:
        print("Check FAILED: the counts are different.")
        sys.exit(1)


if __name__ == "__main__":
    main()
