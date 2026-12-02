"""Day 3 practice: lists, dictionaries and functions with three SKUs from store BR03.

Simulated data only.
"""

# ---- Section 1: a list ----
# A list is like one column on a count sheet: values in a fixed order.
on_hand_list = [400, 900, 25]

print("Section 1: a list")
print("All on hand values:", on_hand_list)
print("First value (position 0):", on_hand_list[0])
print("Number of SKUs:", len(on_hand_list))
print("Total units:", sum(on_hand_list))
print()

# ---- Section 2: a dictionary ----
# A dictionary is like one row on a count sheet: every value has a label (a key).
jar = {
    "sku_id": "SKU0042",
    "product_name": "Glass jar",
    "on_hand": 400,
    "unit_cost": 2.40,
    "daily_demand": 8,
}

print("Section 2: a dictionary")
print("Product:", jar["product_name"])
print("On hand:", jar["on_hand"])
print()

# ---- Section 3: a list of dictionaries ----
# The whole count sheet: a list of rows, and each row is a dictionary.
stock = [
    jar,
    {"sku_id": "SKU0107", "product_name": "Phone case", "on_hand": 900, "unit_cost": 1.80, "daily_demand": 3},
    {"sku_id": "SKU0233", "product_name": "Kids puzzle", "on_hand": 25, "unit_cost": 6.00, "daily_demand": 0},
]


# ---- Section 4: two functions ----
def stock_value(row):
    """Stock value at cost for one row: on hand x unit cost."""
    return row["on_hand"] * row["unit_cost"]


def days_of_cover(row):
    """Days of cover for one row: on hand / daily demand.

    Returns None when demand is 0, because the cover cannot be calculated.
    None means "no answer", which is different from 0 days.
    """
    if row["daily_demand"] == 0:
        return None
    return row["on_hand"] / row["daily_demand"]


# ---- Section 5: a loop with a running total ----
print("Section 5: stock value and days of cover per SKU")
total_value = 0
for row in stock:
    value = stock_value(row)
    cover = days_of_cover(row)
    total_value = total_value + value
    print(row["product_name"], "| value:", round(value, 2), "| days of cover:", cover)

print("Total stock value (EUR):", round(total_value, 2))
