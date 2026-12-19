item_1 = "USB-C cable 1m"
quantity_1 = 260
cost_1 = 2.25
avg_daily_sales_1 = 12

item_2 = "Phone case universal"
quantity_2 = 900
cost_2 = 1.80
avg_daily_sales_2 = 3


stock_value_1 = (quantity_1 * cost_1)
days_of_cover_1 = (quantity_1 / avg_daily_sales_1)

stock_value_2 = (quantity_2 * cost_2)
days_of_cover_2 = (quantity_2 / avg_daily_sales_2)

print("Item:", item_1)
print("Stock value:", stock_value_1)
print("Days of cover:", days_of_cover_1)
print("______")
print("Item:", item_2)
print("Stock value:", stock_value_2)
print("Days of cover:", days_of_cover_2)
print("______")
print("Total Stock Value:", stock_value_1 + stock_value_2)