"""Tests for src/data/generate_master_data.py (generator v1, master data).

The tests build the tables in memory with 500 SKUs to stay fast.
Nothing is written to data/generated/. Simulated data only.
"""

import sys
from pathlib import Path

import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src" / "data"))

import generate_master_data as gen  # noqa: E402


@pytest.fixture(scope="module")
def tables():
    return gen.generate_all(num_skus=500, seed=42)


def test_same_seed_gives_same_tables(tables):
    again = gen.generate_all(num_skus=500, seed=42)
    for name in tables:
        pd.testing.assert_frame_equal(tables[name], again[name])


def test_different_seed_gives_different_products(tables):
    other = gen.generate_all(num_skus=500, seed=7)
    assert not tables["products"].equals(other["products"])


def test_row_counts(tables):
    assert len(tables["branches"]) == 12          # 10 stores + 2 warehouses
    assert len(tables["suppliers"]) == 10
    assert len(tables["supplier_warehouse_lead_times"]) == 20   # 10 x 2
    assert len(tables["products"]) == 500


def test_generated_tables_pass_all_rules(tables):
    gen.validate(tables)   # raises ValueError if a rule is broken


def test_every_subcategory_is_used(tables):
    products = tables["products"]
    assert products["category"].nunique() == 16
    assert products["subcategory"].nunique() == 110


def test_stores_supplied_by_warehouse_of_their_region(tables):
    branches = tables["branches"].set_index("branch_id")
    stores = branches[branches["branch_type"] == "store"]
    for _, store in stores.iterrows():
        warehouse = branches.loc[store["supplying_branch_id"]]
        assert warehouse["branch_type"] == "warehouse"
        assert warehouse["region"] == store["region"]


def test_validate_catches_price_below_cost(tables):
    broken = {name: table.copy() for name, table in tables.items()}
    broken["products"].loc[0, "unit_price"] = broken["products"].loc[0, "unit_cost"] - 1
    with pytest.raises(ValueError, match="unit_price below unit_cost"):
        gen.validate(broken)


def test_validate_catches_orphan_supplier(tables):
    broken = {name: table.copy() for name, table in tables.items()}
    broken["products"].loc[0, "supplier_id"] = "SUP15"
    with pytest.raises(ValueError, match="orphan supplier_id"):
        gen.validate(broken)


def test_margin_follows_category_range(tables):
    """Median gross margin per category sits inside its range.

    Rounding up to .x9 adds a little margin, so 5 points of room are allowed
    above the top of the range.
    """
    products = tables["products"]
    margin = (products["unit_price"] - products["unit_cost"]) / products["unit_price"]
    median_by_category = margin.groupby(products["category"]).median()
    for category, median in median_by_category.items():
        low, high = gen.CATEGORY_RULES[category]["margin"]
        assert low <= median <= high + 0.05, f"{category}: median margin {median:.2f}"
