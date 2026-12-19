# Day 8, 18 to 19 Dec 2026: demand variation, first Python variables, SQL aggregates and WHERE, first StockPilot report

Status: done (19 Dec 2026). First session under D-038 (skill gates). No gate passed yet. All numbers are simulated
(branch BR03, table stock_snapshot, 20 items).

## 1. Learning objectives
- P1: describe how much an item's demand varies with the mean, the standard deviation and the coefficient of
  variation, and say why it matters for safety stock (Chopra 12.2).
- Y1: store values in variables, calculate with them and print the result.
- S1: summarise a table with COUNT, SUM, AVG, MIN and MAX, for the whole branch and by category; filter rows
  with WHERE.
- Write the first StockPilot report file and explain it.

## 2. Previous knowledge required
- Day 6: GROUP BY through the Excel pivot; the portable SQL rule.
- Day 3: the 20-item stock sample (3087 units on hand).

## 3. Supply chain explanation

Business problem: two items can sell the same amount on average and still need different safety stock, because
one sells steadily and the other jumps up and down.

- **Mean (average demand):** total demand divided by the number of periods.
- **Standard deviation (sigma):** how far demand usually moves away from the mean. Excel: `=STDEV.S(range)`.
- **Coefficient of variation (CV)** = standard deviation / mean. It lets two items of different size be compared.
  A higher CV means less predictable demand.
- Variation is the input to safety stock (gate P3): the more demand varies, the more safety stock is needed for
  the same service level.
- **Daily morning check for a planner:** overall position, stockouts, non-moving stock, low stock and fast movers.
  This is the report written today.
- **Zero demand does not prove dead stock.** Check the transaction history first. No history suggests a new item.
  History but no recent sales suggests dead stock: consider return to vendor or clearance. Count the item to
  confirm that the system quantity is right before acting.
- **Electronics accessories hold 1218 units.** SKU0004 has 900 units at 3 a day, which is 300 days of cover;
  SKU0005 has 260 units at 12 a day, about 21.7 days. The data points to overstock on SKU0004. A system and
  physical difference can only be confirmed by a count.

## 4. Technical explanation

1. **Variables (Python).** `units = 35` stores a value under a name; `stock_value = units * unit_cost`
   calculates with it; `print(...)` shows it.
2. **Aggregates (SQL).** `COUNT(*)` counts rows, `SUM` adds, `AVG` averages, `MIN` and `MAX` find the
   lowest and highest. Without GROUP BY they give one row for the whole table.
3. **COUNT(*) and COUNT(column).** `COUNT(column)` skips NULL values. Zero is a value, not NULL.
4. **WHERE** keeps only the rows that meet a condition, like an Excel filter. Text goes in single quotes
   (`category = 'Toys'`); numbers do not.
5. **Comparison operators:** `=`, `<`, `>`, `<=`, `>=`, `<>`. SKU0010 sells exactly 5.0 a day, so
   `> 5` gives 6 items and `>= 5` gives 7.
6. **Order of execution:** FROM, then WHERE, then GROUP BY, then SELECT. The order of writing is SELECT, FROM,
   WHERE, GROUP BY.
7. **Disappearing groups.** WHERE runs before GROUP BY. A category with no row left after WHERE is missing from
   the result instead of showing 0 (Home and Stationery in the `avg_daily_demand > 5` example).
8. **GROUP BY or not.** "How many per category?" needs GROUP BY. "How many in the branch?" needs one number and
   no GROUP BY.
9. **Comments.** A line that starts with `--` is a note for the reader. SQLite skips it to the end of the line.

## 5. Practical demonstration
Whole branch, then by category:

```sql
SELECT COUNT(*), SUM(on_hand_units), AVG(on_hand_units), MIN(on_hand_units), MAX(on_hand_units)
FROM stock_snapshot;
```

Result: 20 items, 3087 units, average 154.35, lowest 0 (SKU0013), highest 900 (SKU0004).

## 6. Step-by-step implementation
1. Predict each result before running the query.
2. Write the whole-table aggregates, then the same with `GROUP BY category`.
3. Add WHERE: fill in the blank, then change one operator and predict the new count.
4. Combine WHERE with GROUP BY and predict which categories disappear.
5. Write the six report queries in database/queries/inventory_health_summary.sql under their comments.
6. Run the file and compare each table with the Expected line above it.

## 7. Complete code
- database/queries/inventory_health_summary.sql: R1 branch overview, R2 stockouts, R3 non-moving stock, R4
  category summary, R5 low stock by category, R6 fast movers (queries written by the learner).
- practice/y1_stock_value.py and practice/y1_ex2.py (Python, written by the learner).
- practice/p1_demand_variation.xlsx (Excel, built by the learner).

## 8. PowerShell commands
```powershell
.\.venv\Scripts\Activate.ps1
python practice\y1_ex2.py
sqlite3 -box database\stockpilot.db ".read database/queries/inventory_health_summary.sql"
python -m pytest -q
```

## 9. Expected output
- y1_ex2.py: total stock value 2205.0.
- R1: 20, 3087, 154.35, 0, 900.
- R2: SKU0013, Personal care, 0 units, 7.0 a day.
- R3: SKU0016 (Stationery, 45 units), SKU0017 (Toys, 25 units).
- R4: 6 rows; Electronics accessories 4 items, 1218 units, average 304.5.
- R5: Electronics accessories 2, Home 1, Kitchen 1, Personal care 2, Stationery 1, Toys 1.
- R6: one row, 7.
- pytest: 20 passed.

## 10. Common errors and solutions
| Error | What it looks like | Fix |
|---|---|---|
| SQL typed straight into PowerShell | `SELECT` or `*` "is not recognized" | Run it through `sqlite3 database\stockpilot.db "..."` |
| Query on a comment line | `-- TODO: SELECT ...` runs and prints nothing, no error | Put the query on its own line without `--` |
| GROUP BY on a one-number question | R6 gave 5 rows (1, 1, 2, 2, 1) instead of 7 | Remove GROUP BY and the category column |
| `>` where `>=` is meant | 6 items instead of 7 (SKU0010 sells exactly 5.0) | Read the question: "5 or more" means `>=` |
| Quoted column name | `GROUP BY 'sku_id'` groups by the text, not the column | No quotes around column names |
| Wrong column name | `no such column: average_daily_demand` | Copy the name exactly: `avg_daily_demand` |

## 11. Practical exercise
Own query: items with fewer than 100 units, by category. Result: Electronics accessories 2, Home 2, Kitchen 1,
Personal care 2, Stationery 1, Toys 3. Predicted Toys 3 and no missing category: both right.

## 12. Knowledge check
1. What is the difference between `COUNT(*)` and `COUNT(avg_daily_demand)` if one row has NULL demand?
2. Why does `WHERE avg_daily_demand > 5` give 6 items and `>= 5` give 7?
3. After `WHERE on_hand_units < 50 GROUP BY category`, why would a category with no low-stock item be missing?
4. Two items both average 10 units a day; one has a standard deviation of 1, the other 6. Which needs more safety
   stock, and why?
5. An item shows zero demand. What do you check before calling it dead stock?

## 13. Git commit instructions
Format in GITHUB_PORTFOLIO_PLAN.md section 2, after the learner agrees.

## 14. Completion checklist
- [x] Y1 exercises 1 and 2
- [ ] Y1 gate passed independently
- [x] P1 gate problem solved independently (recall check due Day 9)
- [x] S1 aggregates and GROUP BY
- [x] WHERE taught and practised
- [ ] S1 gate on new problems (Day 9)
- [x] First StockPilot report written, run and explained
- [x] pytest 20 passed

## 15. Next lesson preview
Day 9: recall check without notes, S1 gate on new problems, Y1 gate retry, and the first course lessons from the
course schedule (Kaggle Intro to SQL lessons 1 and 2, SAP End-to-End Unit 1, Hugging Face Agents Unit 1).
