"""Day 4 build: profile a stock file and report data quality problems.

What it does:
    1. Reads a stock CSV file with pandas.
    2. Runs four checks, each linked to a data quality dimension.
    3. Prints every problem it finds, with the CSV line number.
    4. Saves the same report as a JSON file in data/generated/.

It never changes or deletes data. It only reports. The data owner decides what to fix.

How to run (from the project folder, with .venv active):
    python scripts\\profile_stock.py
    python scripts\\profile_stock.py data\\sample\\day03_stock_sample.csv

Simulated data only.
"""

import json
import sys
from pathlib import Path

import pandas as pd

DEFAULT_FILE = "data/sample/day04_planted_problems.csv"
REPORT_FILE = "data/generated/profile_report.json"

# One row in the file = one SKU in one branch. This is the grain of the file.
KEY_COLUMNS = ["sku_id", "branch_id"]

# Columns that must hold numbers, and the smallest value each one may have.
# on_hand_units: 0 is allowed (a stockout). unit_cost: must be above 0.
NUMBER_RULES = {
    "on_hand_units": {"min": 0, "rule": "must be 0 or more"},
    "unit_cost": {"min": 0.01, "rule": "must be above 0"},
}


def csv_line(index):
    """Turn a pandas row number into the line number you see in the CSV file.

    pandas counts rows from 0, and line 1 of the file is the header,
    so row 0 in pandas is line 2 in the file.
    """
    return int(index) + 2


def load_file(path):
    """Read the CSV file. Return None if the file does not exist."""
    try:
        return pd.read_csv(path)
    except FileNotFoundError:
        print("File not found:", path)
        return None


# ---- Check 1: empty cells (Completeness) ----
def check_missing(stock):
    problems = []
    for column in stock.columns:
        empty_rows = stock[stock[column].isna()]
        for index, row in empty_rows.iterrows():
            problems.append({
                "check": "empty cell",
                "dimension": "Completeness",
                "line": csv_line(index),
                "sku_id": row["sku_id"],
                "column": column,
                "value": None,
            })
    return problems


# ---- Check 2: the same SKU and branch twice (Uniqueness) ----
def check_duplicates(stock):
    problems = []
    repeated = stock[stock.duplicated(subset=KEY_COLUMNS, keep=False)]
    for index, row in repeated.iterrows():
        problems.append({
            "check": "duplicate sku_id + branch_id",
            "dimension": "Uniqueness",
            "line": csv_line(index),
            "sku_id": row["sku_id"],
            "column": "sku_id, branch_id",
            "value": row["sku_id"] + " / " + row["branch_id"],
        })
    return problems


# ---- Check 3 and 4: not a number, or below the minimum (Validity) ----
def check_numbers(stock):
    problems = []
    for column, rule in NUMBER_RULES.items():
        # Like Excel "Convert to Number": text that is not a number becomes empty (NaN).
        as_numbers = pd.to_numeric(stock[column], errors="coerce")

        for index, row in stock.iterrows():
            original = row[column]
            number = as_numbers[index]

            if pd.isna(original):
                continue  # already reported by check_missing

            if pd.isna(number):
                problems.append({
                    "check": "not a number",
                    "dimension": "Validity",
                    "line": csv_line(index),
                    "sku_id": row["sku_id"],
                    "column": column,
                    "value": str(original),
                })
            elif number < rule["min"]:
                problems.append({
                    "check": column + " " + rule["rule"],
                    "dimension": "Validity",
                    "line": csv_line(index),
                    "sku_id": row["sku_id"],
                    "column": column,
                    "value": float(number),
                })
    return problems


def print_report(path, stock, problems):
    print("Profiling report (simulated data)")
    print("File:", path)
    print("Rows:", len(stock))
    print("Problems found:", len(problems))
    print()
    for p in problems:
        print("Line", p["line"], "|", p["sku_id"], "|", p["dimension"], "|",
              p["check"], "| column:", p["column"], "| value:", p["value"])
    if not problems:
        print("No problems found by these checks.")
        print("This does not prove the data is correct (Accuracy needs a physical count).")


def save_report(path, stock, problems):
    report = {
        "file": path,
        "rows": len(stock),
        "problems_found": len(problems),
        "problems": problems,
    }
    Path(REPORT_FILE).parent.mkdir(parents=True, exist_ok=True)
    with open(REPORT_FILE, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=2)
    print()
    print("Report saved to", REPORT_FILE)


if __name__ == "__main__":
    file_path = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_FILE
    stock = load_file(file_path)
    if stock is not None:
        problems = check_missing(stock) + check_duplicates(stock) + check_numbers(stock)
        problems.sort(key=lambda p: p["line"])
        print_report(file_path, stock, problems)
        save_report(file_path, stock, problems)
