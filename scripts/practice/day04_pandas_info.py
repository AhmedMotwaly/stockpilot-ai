"""Day 4 practice: use info() to see the type pandas gave each column.

The good file has numbers in on_hand_units.
The bad file has one cell typed as "12 pcs".
pandas does not crash on it: it quietly reads the whole column as text.
info() shows this, so we catch it before any calculation.
All values are simulated.
"""

import pandas as pd

good = pd.read_csv("data/sample/day03_stock_sample.csv")
bad = pd.read_csv("data/sample/day04_bad_count.csv")

print("===== GOOD FILE =====")
good.info()

print()
print("===== BAD FILE =====")
bad.info()

print()
print("===== TOTAL UNITS =====")
print("Good file:", good["on_hand_units"].sum())
print("Bad file: ", bad["on_hand_units"].sum())
