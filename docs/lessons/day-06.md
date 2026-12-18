# Day 6, 13 to 18 Dec 2026: What a good dataset needs, data dictionary review, generator v1, SQL GROUP BY

Status: done (18 Dec 2026). Day 6 ran over several sessions. All numbers are simulated.

## 1. Learning objectives
- Name the keys, dates and relationships a retail dataset needs.
- Read a data dictionary and log questions on it (DEL-02).
- Explain what the master data generator v1 produces and why it uses a seed.
- Write SQL with a calculated column, a formula in WHERE, two conditions with AND, and GROUP BY.

## 2. Previous knowledge required
- Day 3: the 20-SKU stock sample (9,111.40 EUR at cost). Day 5: SELECT, WHERE, AND, SUM, COUNT, ORDER BY.

## 3. Supply chain explanation

Business problem: a dataset that does not match how stores, warehouses and suppliers really work gives
plausible but wrong answers.

- **Master data** describes things (products, branches, suppliers). **Transaction data** records events.
- **Item hierarchy:** category, then subcategory (16 categories, 110 subcategories).
- **Sellable unit and supplier pack:** cost and price are per sellable unit (one barcode); pack_size is units
  per carton. Orders are counted in sellable units, not packs.
- **Regional warehouses:** WH01 North supplies BR01 to BR05, WH02 South supplies BR06 to BR10.
- **Lead time per supplier and warehouse:** an import shipment to the farther warehouse takes longer.
- **MOV and MOQ:** minimum order value (money) versus minimum order quantity (units).
- **Gross margin and markup:** cost 2.40, price 4.99 gives margin 0.519 and markup 1.079.
- **Days of cover** = on-hand units / average daily demand. 18 units at 2 a day = 9 days.
- **Non-moving stock:** units on hand with zero demand. In BR03, 433.50 EUR is held by two items. First check
  the item is not new; then return to vendor, transfer to another branch, or mark down.

## 4. Technical explanation

1. **Seed.** The generator uses seed 42, so the same run always gives the same files.
2. **Validation before saving.** The generator checks every dictionary rule and refuses to save broken data.
3. **Calculated column.** `on_hand_units / avg_daily_demand AS days_of_cover`. `AS` only names the result;
   it does not calculate anything.
4. **AND.** Both conditions must be true. The extra condition can change nothing today and still protect
   the report from tomorrow's data.
5. **GROUP BY** puts the rows of each category together and gives one row per category, like the Rows area
   of an Excel pivot. One category only: `WHERE` (like SUMIF). Every category at once: `GROUP BY` (like a pivot).
6. **SQLite is lenient.** Without GROUP BY, `SELECT category, SUM(on_hand_units)` returns one row labelled
   Kitchen with the branch total 3087. Oracle and SQL Server give an error instead.

**Portable SQL rule (agreed 18 Dec 2026):** every column in SELECT that is not inside SUM or COUNT goes in
GROUP BY; in WHERE, repeat the formula rather than the AS name; sort an aggregate by its AS name or by the
aggregate itself.

## 5. Practical demonstration
Generator: `python src\data\generate_master_data.py` wrote 12 branches, 10 suppliers, 20 lead times and
5,000 products, and passed every rule. SKU00001 was identical in two runs.

## 6. Step-by-step implementation
1. Review DATA_DICTIONARY.md one file at a time; log each question as Q-01 to Q-13.
2. Record the approved changes as D-035 to D-037.
3. Write and test the master data generator.
4. Write SQL Q1 to Q3 by hand on stock_snapshot.

## 7. Complete code
- src/data/generate_master_data.py and tests/test_generate_master_data.py
- database/queries/day06_exercises.sql (Q1 to Q5, with expected results)

## 8. PowerShell commands
```powershell
.\.venv\Scripts\Activate.ps1
python src\data\generate_master_data.py
python -m pytest -q
sqlite3 -box database\stockpilot.db ".read database/queries/day06_exercises.sql"
```

## 9. Expected output
- pytest: 20 passed.
- Q1: 2 rows, SKU0013 (0.0 days) then SKU0006 (9.0 days).
- Q2: 2 rows, SKU0016 (283.50 EUR) then SKU0017 (150.00 EUR).
- Q3: 6 rows, 1218, 555, 525, 320, 247, 222 (3087 units in total).
- Q4: 6 rows, two categories with 4 items and four with 3 (20 items).
- Q5: 6 rows, 3071.0 down to 567.3; without GROUP BY, 9111.4 for the branch.

## 10. Common errors and solutions
| Error | What it looks like | Fix |
|---|---|---|
| `AS` used instead of a formula | `avg_daily_demand AS days_of_cover` shows demand under the wrong name (shampoo with 0 units shows 7 days) | Write the division |
| WHERE on the wrong column | `WHERE avg_daily_demand < 14` returns all 20 rows | Filter on the days-of-cover formula |
| Column without GROUP BY | One row, Kitchen 3087 | Add `GROUP BY category` |
| ORDER BY a plain column after GROUP BY | Sort order breaks (222 above 247) | `ORDER BY total_units DESC` |

## 11. Practical exercise
Excel pivot on data/sample/day03_stock_sample.csv: category in Rows, on_hand_units in Values. Sum gives the
same six totals as Q3 (3087 in total); Count gives the items of Q4 (20 in total).

| Excel pivot | SQL |
|---|---|
| category in Rows | `GROUP BY category` |
| Sum of on_hand_units in Values | `SUM(on_hand_units)` |
| Count in Values | `COUNT(*)` |
| Rows area empty | no `GROUP BY`: one number for the branch |
| One category only, with SUMIF | `WHERE category = 'Toys'` |

Sum gives quantity (Toys: 320 units). Count gives items (Toys: 4 items). Always say which one is meant.

## 12. Knowledge check
Baseline quiz, 18 Dec 2026 (results in SKILLS_MATRIX.md):
1. SCOR processes: Plan, Source, Make, Deliver, Return, Enable.
2. System 50, count 42, unit cost 3 EUR: -8 units, -24 EUR. Causes: theft, unrecorded damage, receiving error, wrong item scanned.
3. Reorder point = 10 x 5 + 20 = 70 units.
4. Sales 100, 120, 110, 130: naive forecast 130; 4-week moving average 115.
5. `=SUMIF(C2:C21, "Toys", E2:E21)`.
6. A DAX measure is a calculation that Power BI evaluates for whatever the report is filtered to.
7. An evidence record shows where each number in an AI answer came from, so a person can check it.
8. A chatbot answers in text; an agent also uses tools (runs a query, reads a file) and answers with the result.

## 13. Git commit instructions
`docs: complete day 6 with sql exercises, baseline skills and lesson notes` (after the learner agrees).

## 14. Completion checklist
- [x] DEL-02 data dictionary reviewed, 13 questions logged
- [x] Generator v1 with tests
- [x] SQL Q1 to Q3
- [x] GROUP BY understood through the Excel pivot
- [x] SQL Q4 and Q5, Excel pivot
- [x] Baseline skills quiz (DEL-03)

## 15. Next lesson preview
Lag review first (Day 6 finished 20 days behind plan). Then Day 8: demand patterns (smooth, intermittent,
seasonal), pytest modules and imports, and configuration for the seeded generator.
