-- Day 6 exercises: SQL on the stock_snapshot table (simulated data, branch BR03).
-- Written by hand by the learner; checked against the expected results below.
-- Run every query in this file:
--   sqlite3 -box database\stockpilot.db ".read database/queries/day06_exercises.sql"
--
-- Portable SQL rule (agreed 18 Dec 2026): write queries that also run on Oracle and SQL Server.
--   1. Every column in SELECT that is not inside SUM or COUNT goes in GROUP BY.
--   2. In WHERE, repeat the formula; do not use the AS name.

-- Q1. Items with less than 14 days of cover, the one that runs out first at the top.
-- Days of cover = on-hand units / average daily demand.
-- Expected: 2 rows. SKU0013 (0.0 days, stockout) then SKU0006 (9.0 days).
-- Items with zero demand give no answer (division by zero) and drop out; see Q2.
SELECT sku_id, product_name, on_hand_units, avg_daily_demand,
       on_hand_units / avg_daily_demand AS days_of_cover
FROM stock_snapshot
WHERE on_hand_units / avg_daily_demand < 14
ORDER BY days_of_cover;

-- Q2. Non-moving stock: items with stock on hand but zero average daily demand.
-- Stock value = on-hand units x unit cost.
-- Expected: 2 rows. SKU0016 (283.50 EUR) then SKU0017 (150.00 EUR); 433.50 EUR in total.
SELECT sku_id, product_name, on_hand_units, unit_cost, avg_daily_demand,
       on_hand_units * unit_cost AS stock_value
FROM stock_snapshot
WHERE avg_daily_demand = 0
  AND on_hand_units > 0
ORDER BY stock_value DESC;

-- Q3. Total on-hand units per category, largest first.
-- GROUP BY puts the rows of each category together, like the Rows area of an Excel pivot.
-- Expected: 6 rows, 1218, 555, 525, 320, 247, 222; 3087 units in total.
SELECT category, SUM(on_hand_units) AS total_units
FROM stock_snapshot
GROUP BY category
ORDER BY total_units DESC;

-- Q4. Number of items per category, largest first.
-- COUNT(*) counts rows (items), like "Count" in an Excel pivot. SUM adds quantities.
-- Expected: 6 rows. Two categories with 4 items, four with 3; 20 items in total.
SELECT category, COUNT(*) AS items
FROM stock_snapshot
GROUP BY category
ORDER BY items DESC;

-- Q5. Total stock value per category, largest first.
-- Expected: 6 rows, 3071.0, 1906.0, 1839.5, 973.1, 754.5, 567.3.
SELECT category, SUM(on_hand_units * unit_cost) AS total_value
FROM stock_snapshot
GROUP BY category
ORDER BY total_value DESC;

-- Q5 check. No GROUP BY (an empty Rows area in a pivot): one number for the whole branch.
-- Expected: 9111.4, the Day 3 total.
SELECT SUM(on_hand_units * unit_cost) AS total_value
FROM stock_snapshot;
