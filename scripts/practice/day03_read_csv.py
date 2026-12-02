"""Day 3 build: read a 20-row stock file, then compute stock value and days of cover.

Input file: data/sample/day03_stock_sample.csv (one store, BR03, 20 SKUs).
Run this script from the project folder (C:\\Users\\vanta\\StockPilot-AI).

Simulated data only.
"""

import csv

CSV_PATH = "data/sample/day03_stock_sample.csv"


# ---- Function 1: read the file ----
def load_stock(path):
    """Read the CSV file and return a list of dictionaries, one per SKU.

    The csv module reads every value as text. "400" is text, not a number,
    so the number columns are converted here: whole numbers with int(),
    numbers with decimals with float().
    """
    rows = []
    with open(path, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for line in reader:
            row = {
                "sku_id": line["sku_id"],
                "product_name": line["product_name"],
                "category": line["category"],
                "on_hand": int(line["on_hand_units"]),
                "unit_cost": float(line["unit_cost"]),
                "daily_demand": float(line["avg_daily_demand"]),
            }
            rows.append(row)
    return rows


# ---- Function 2: stock value at cost (KPI 1) ----
def stock_value(row):
    """Stock value at cost for one SKU: on hand x unit cost."""
    return row["on_hand"] * row["unit_cost"]


# ---- Function 3: days of cover (KPI 4) ----
def days_of_cover(row):
    """Days of cover for one SKU: on hand / average daily demand.

    Returns None when demand is 0: the cover cannot be calculated
    (the item does not sell). None is different from 0 days.
    """
    if row["daily_demand"] == 0:
        return None
    return row["on_hand"] / row["daily_demand"]


# ---- Main part: use the three functions ----
if __name__ == "__main__":
    stock = load_stock(CSV_PATH)
    print("Rows read:", len(stock))
    print()

    total_value = 0
    for row in stock:
        value = stock_value(row)
        cover = days_of_cover(row)
        total_value = total_value + value

        if cover is None:
            cover_text = "no sales"
        else:
            cover_text = str(round(cover, 1)) + " days"

        print(row["sku_id"], "|", row["product_name"], "| value:", round(value, 2), "EUR | cover:", cover_text)

    print()
    print("Total stock value at cost (EUR):", round(total_value, 2))
