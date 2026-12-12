-- Day 5: eight first queries on the stock_snapshot table (simulated data, branch BR03).
-- Load the table first:
--   python scripts\load_stock_to_sqlite.py
-- Then run every query in this file:
--   sqlite3 -box database\stockpilot.db ".read database/queries/day05_first_queries.sql"
--
-- COUNT(*) answers "how many items (SKUs)?".
-- SUM(on_hand_units) answers "what is the total quantity (units)?".

-- Q1. How many items are in the table?
-- Expected: 1 row, 20
SELECT COUNT(*) AS items
FROM stock_snapshot;

-- Q2. How many items are in the Kitchen category?
-- Expected: 1 row, 3
SELECT COUNT(*) AS kitchen_items
FROM stock_snapshot
WHERE category = 'Kitchen';

-- Q3. How many items are out of stock?
-- Expected: 1 row, 1
SELECT COUNT(*) AS out_of_stock
FROM stock_snapshot
WHERE on_hand_units = 0;

-- Q4. What is the total quantity on hand in the Kitchen category?
-- Expected: 1 row, 555
SELECT SUM(on_hand_units) AS kitchen_units
FROM stock_snapshot
WHERE category = 'Kitchen';

-- Q5. Which items have fewer than 50 units on hand, lowest quantity first?
-- Expected: 8 rows, SKU0013 first
SELECT sku_id, product_name, on_hand_units
FROM stock_snapshot
WHERE on_hand_units < 50
ORDER BY on_hand_units;

-- Q6. How many days of cover does each Electronics accessories item have, lowest first?
-- Expected: 4 rows, SKU0006 first
SELECT sku_id, on_hand_units, avg_daily_demand,
       on_hand_units / avg_daily_demand AS days_of_cover
FROM stock_snapshot
WHERE category = 'Electronics accessories'
ORDER BY days_of_cover;

-- Q7. What is the total value of each Toys item, highest total value first?
-- Expected: 4 rows, SKU0018 first
SELECT sku_id, on_hand_units, unit_cost,
       on_hand_units * unit_cost AS stock_value
FROM stock_snapshot
WHERE category = 'Toys'
ORDER BY stock_value DESC;

-- Q8. What is the total inventory value of the branch, at cost?
-- Expected: 1 row, 9111.4
SELECT SUM(on_hand_units * unit_cost) AS total_value
FROM stock_snapshot;
