-- Inventory health summary for one branch (simulated data, branch BR03, table stock_snapshot).
-- The report a planner runs every morning: overall position, stockouts, non-moving stock,
-- low stock and fast movers by category. It grows with each SQL gate (CASE labels at S3,
-- joins to products and suppliers at S4).
--
-- Load the table first:
--   python scripts\load_stock_to_sqlite.py
-- Run the whole report:
--   sqlite3 -box database\stockpilot.db ".read database/queries/inventory_health_summary.sql"
--
-- Portable SQL rule (agreed 18 Dec 2026): every column in SELECT that is not inside an
-- aggregate (COUNT, SUM, AVG, MIN, MAX) goes in GROUP BY.

-- R1. Branch overview: number of items, total units, average, lowest and highest units on hand.
-- Expected: 1 row. 20 items, 3087 units, average 154.35, lowest 0, highest 900.

SELECT COUNT(*) AS number_of_items, SUM(on_hand_units) AS total_qty, AVG(on_hand_units) AS average_qty_on_hand, MIN(on_hand_units) AS lowest_qty_on_hand, MAX(on_hand_units) AS highest_qty_on_hand FROM stock_snapshot;


-- R2. Stockouts: items with zero units on hand. Show sku_id, category, on_hand_units, avg_daily_demand.
-- Expected: 1 row. SKU0013, Personal care, 0 units, 7.0 a day.

SELECT sku_id, category, on_hand_units, avg_daily_demand FROM stock_snapshot WHERE on_hand_units = 0;


-- R3. Non-moving stock: items whose average daily demand is zero. Show sku_id, category, on_hand_units.
-- Expected: 2 rows. SKU0016 (Stationery, 45 units) and SKU0017 (Toys, 25 units).
-- A zero demand can mean dead stock or a new item; check the sales history before acting.

SELECT sku_id, category, on_hand_units FROM stock_snapshot WHERE avg_daily_demand = 0;


-- R4. Category summary: for each category, number of items, total units, average,
-- lowest and highest units on hand.
-- Expected: 6 rows. Electronics accessories 4, 1218, 304.5, 18, 900;
-- Home 3, 247, 82.33, 22, 150; Kitchen 3, 555, 185.0, 35, 400;
-- Personal care 3, 222, 74.0, 0, 210; Stationery 3, 525, 175.0, 45, 300; Toys 4, 320, 80.0, 25, 140.

SELECT category, COUNT(*) AS number_of_items, SUM(on_hand_units) AS total_qty, AVG(on_hand_units) AS average_qty_on_hand, MIN(on_hand_units) AS lowest_qty_on_hand, MAX(on_hand_units) AS highest_qty_on_hand FROM stock_snapshot GROUP BY category;


-- R5. Low stock by category: number of items with fewer than 50 units on hand.
-- Expected: 6 rows. Electronics accessories 2, Home 1, Kitchen 1, Personal care 2, Stationery 1, Toys 1.
-- A category with no low-stock item would be missing from the result, not shown as 0.

SELECT category, COUNT(*) AS number_of_items FROM stock_snapshot WHERE on_hand_units < 50 GROUP BY category;


-- R6. Fast movers: number of items selling 5 or more units a day.
-- Expected: 1 row, 7.

SELECT COUNT(*) AS number_of_items FROM stock_snapshot WHERE avg_daily_demand >= 5;
