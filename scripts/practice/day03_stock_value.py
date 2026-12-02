"""Day 3 build: stock value and days of cover for one store, read from a CSV file.

Input file : data/sample/day03_stock_sample.csv (store BR03, 20 SKUs)
Run from   : C:\\Users\\vanta\\StockPilot-AI

Business questions this script answers:
  1. How much money is sitting on the shelves of this store?
  2. For each SKU, how many days will the stock on hand last?

Formulas:
  sku_value     = on_hand_units * unit_cost          (stock value, at cost)
  total_value   = sum of sku_value for every SKU
  days_of_cover = on_hand_units / avg_daily_demand   (BUSINESS_RULES.md, BR-13)

Dividing by zero is impossible, so avg_daily_demand is checked before the
division. A SKU with stock but no demand is not a bug in the data: it is
dead stock, and it is reported as NO DEMAND instead of a number.

Simulated data only. No employer data.
"""

import csv

# Path to the data file, relative to the project folder.
CSV_PATH = "data/sample/day03_stock_sample.csv"

# The running total. It starts at zero, like clearing a calculator.
total_value = 0.0

print("SKU", "UNITS", "COST", "VALUE", "DAYS OF COVER")

with open(CSV_PATH, newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)

    for row in reader:
        # The csv module returns every value as text, so "400" is text,
        # not a number. Convert before calculating:
        # whole numbers with int(), numbers with decimals with float().
        units = int(row["on_hand_units"])
        cost = float(row["unit_cost"])
        demand = float(row["avg_daily_demand"])

        sku_value = units * cost

        # Add this SKU to the running total.
        total_value = total_value + sku_value

        # Guard: ask about the divisor before dividing by it.
        if demand > 0:
            cover = round(units / demand, 1)
        else:
            cover = "NO DEMAND"

        print(row["sku_id"], units, cost, round(sku_value, 2), cover)

# Not indented, so this runs once, after every row has been added.
print("---")
print("Total stock value (EUR):", round(total_value, 2))
