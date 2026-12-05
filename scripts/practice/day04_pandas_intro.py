"""Day 4 practice: read a CSV file with pandas and look at the first rows.

pandas reads the whole file into a table called a DataFrame.
head() shows the first rows, so we can check the file looks right before using it.
All values are simulated.
"""

import pandas as pd

pd.set_option("display.max_columns", None)  # show all columns instead of hiding some with "..."
pd.set_option("display.width", 200)

stock = pd.read_csv("data/sample/day03_stock_sample.csv")

print("Rows:", len(stock))
print(stock.head(3))
