"""Day 4 practice: info() shows an empty cell as a lower Non-Null Count.

The file has 3 rows. SKU0002 has no unit_cost.
All values are simulated.
"""

import pandas as pd

stock = pd.read_csv("data/sample/day04_missing_cost.csv")
stock.info()
