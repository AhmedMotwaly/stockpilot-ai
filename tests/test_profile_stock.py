"""Tests for scripts/profile_stock.py (Day 4).

The planted file has four known problems. The clean Day 3 file has none.
Simulated data only.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import profile_stock  # noqa: E402

PLANTED = ROOT / "data" / "sample" / "day04_planted_problems.csv"
CLEAN = ROOT / "data" / "sample" / "day03_stock_sample.csv"


def run_all_checks(path):
    stock = profile_stock.load_file(path)
    return (
        profile_stock.check_missing(stock)
        + profile_stock.check_duplicates(stock)
        + profile_stock.check_numbers(stock)
    )


def test_planted_file_reports_empty_cost():
    problems = run_all_checks(PLANTED)
    found = [p for p in problems if p["check"] == "empty cell"]
    assert [(p["sku_id"], p["column"], p["line"]) for p in found] == [("SKU0005", "unit_cost", 6)]


def test_planted_file_reports_duplicate_on_both_lines():
    problems = run_all_checks(PLANTED)
    found = [p for p in problems if p["dimension"] == "Uniqueness"]
    assert sorted(p["line"] for p in found) == [9, 22]
    assert all(p["sku_id"] == "SKU0008" for p in found)


def test_planted_file_reports_text_in_number_column():
    problems = run_all_checks(PLANTED)
    found = [p for p in problems if p["check"] == "not a number"]
    assert [(p["sku_id"], p["value"]) for p in found] == [("SKU0012", "12 pcs")]


def test_planted_file_reports_negative_stock():
    problems = run_all_checks(PLANTED)
    found = [p for p in problems if p["check"] == "on_hand_units must be 0 or more"]
    assert [(p["sku_id"], p["value"]) for p in found] == [("SKU0016", -5.0)]


def test_planted_file_total_problem_count():
    # 4 planted problems; the duplicate is reported on both of its lines.
    assert len(run_all_checks(PLANTED)) == 5


def test_clean_file_has_no_problems():
    # Zero stock (SKU0013) and zero demand (SKU0016, SKU0017) are valid values.
    assert run_all_checks(CLEAN) == []


def test_missing_file_returns_none():
    assert profile_stock.load_file(ROOT / "data" / "sample" / "does_not_exist.csv") is None
