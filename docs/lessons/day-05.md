# Day 5, 7 to 12 Dec 2026: Supplier to store flow, SQL basics, loading a CSV into SQLite

Day 5 ran over several sessions. All numbers are simulated.

## 1. Learning objectives
- Follow stock from supplier to warehouse to store as a list of movements.
- Find a transfer that left the warehouse and was never received.
- Write `SELECT`, `WHERE`, `AND`, `SUM`, `COUNT` and `ORDER BY` by hand.
- Create a table with types and rules, add rows, and drop it.
- Explain what the load script does, and which file is the original and which is the copy.

## 2. Previous knowledge required
- Day 3: the 20-SKU stock sample. Day 4: the six data quality dimensions and the profiling script.

## 3. Supply chain explanation

Business problem: a balance alone does not say how the stock got there. The movements do.

- **Movement ledger.** Each receipt, sale, transfer, adjustment or damage is one row with a signed
  quantity. The balance is the sum of the quantities.
- **Two rows per transfer.** A transfer is a `TRANSFER_OUT` at the sender and a `TRANSFER_IN` at the
  receiver, with the same reference (example: TR0051, -120 at WH01 and +120 at BR03).
- **Open transfer.** An OUT with no IN means the goods are in transit, or the receiver forgot to post the
  receipt. Compare the age of the transfer with the normal transit time to tell them apart, and check
  whether the goods were received at the wrong branch.
- **Master data and transaction data.** Products and branches describe things. Movements record events.

**Items and quantity are different questions.**

| Question in English | SQL | Kitchen example |
|---|---|---|
| How many items (SKUs)? | `COUNT(*)` | 3 items |
| What is the total quantity (units)? | `SUM(on_hand_units)` | 555 units |

**Three different money figures.** Unit cost is for one unit. Total value per item is quantity times unit
cost. Total inventory value is the sum of that over all items. Always say which one is meant.

**Days of cover** = on hand / average daily demand. SKU0006 has more units than SKU0012 (18 against 12)
but runs out first (9 days against 20). SKU0004 has 300 days of cover against the 120-day limit in BR-13:
540 excess units, 972 EUR at cost.

**Zero demand.** Days of cover cannot be calculated. With stock on hand, the item is a candidate for
non-moving (dead) stock: return to vendor or clearance. First check that it is not a new item.

**Count variance.** SKU0018 short by 10 units and SKU0014 over by 10 units gives a net quantity variance
of 0, but a net value variance of -129.00 + 8.50 = -120.50 EUR. Only the variance and the unit cost are
needed, not the system quantity.

## 4. Technical explanation

1. **SQL order.** `SELECT` columns, `FROM` table, `WHERE` condition, `ORDER BY` column. `DESC` puts the
   largest first. `AS` only names the result column.
2. **`CREATE TABLE`** sets the columns, types and rules: `PRIMARY KEY`, `NOT NULL`, `STRICT`.
   `DROP TABLE` removes the table. `INSERT INTO ... VALUES` adds rows.
3. **NULL is not 0.** `SUM` over no matching rows gives an empty result (NULL), with no error. A
   misspelled category looks exactly like this.
4. **Who does what.** Python runs the steps in order. pandas reads the CSV into a table in memory. SQL is
   the language used to talk to the database. SQLite stores the table and enforces its rules.
5. **Original and copy.** The CSV is the original. `stockpilot.db` is a copy that the script can rebuild.
   A database file holds tables as an Excel workbook holds sheets.
6. **Why drop the table first.** The table still holds the rows of the last run, and `CREATE TABLE` stops
   if the table already exists.
7. **Why one fixed table name.** A report that reads `stock_snapshot` always reads the latest stock. One
   table per day would leave reports pointing at old data with no error. History belongs in one table with
   a `snapshot_date` column, as planned for `inventory_snapshots` in DATA_DICTIONARY.md.

## 5. Practical demonstration
Ahmad deleted `database/stockpilot.db`, ran the load script, and the file came back with 20 rows. The date
of the CSV did not change.

## 6. Step-by-step implementation
1. `database/practice/day05_ledger_setup.sql`: seven movements for one SKU, used to practise SQL.
2. `scripts/load_stock_to_sqlite.py`: the load script.
3. `database/queries/day05_first_queries.sql`: eight queries with their expected results.
4. `tests/test_load_stock.py`: four tests.

## 7. Complete code
`scripts/load_stock_to_sqlite.py`:

| Function | Does |
|---|---|
| `read_stock_file` | Reads the CSV with pandas |
| `build_table` | Drops the old table and creates an empty one |
| `load_rows` | Writes every CSV row into the table |
| `count_rows` | Counts the rows in the table |
| `main` | Runs the steps, saves, and compares the two counts |

The primary key is `sku_id` + `branch_id`, because one row is one SKU in one branch. If the table refuses a
row, no rows are saved and the reason is printed.

## 8. PowerShell commands

```powershell
.\.venv\Scripts\Activate.ps1
python scripts\load_stock_to_sqlite.py
python scripts\load_stock_to_sqlite.py data\sample\day04_planted_problems.csv
sqlite3 -box database\stockpilot.db ".read database/queries/day05_first_queries.sql"
python -m pytest -q
```

After the planted file the table is empty. Run the first load again before the queries.

## 9. Expected output

| Query | Question | Rows | Result |
|---|---|---|---|
| Q1 | Items in the table | 1 | 20 |
| Q2 | Items in Kitchen | 1 | 3 |
| Q3 | Items out of stock | 1 | 1 |
| Q4 | Total quantity in Kitchen | 1 | 555 |
| Q5 | Items under 50 units | 8 | SKU0013 first |
| Q6 | Days of cover, Electronics accessories | 4 | SKU0006 first |
| Q7 | Total value per Toys item | 4 | SKU0018 first |
| Q8 | Total inventory value of the branch | 1 | 9,111.40 EUR |

Q8 matches the Day 3 script. `pytest`: 11 passed.

## 10. Common errors and solutions

| Error or symptom | Cause | Fix |
|---|---|---|
| `table ... already exists` | `CREATE TABLE` on an existing table | Drop it first |
| `UNIQUE constraint failed` | The key is already in the table | Check for a duplicate row |
| `NOT NULL constraint failed` | A required value is empty | Fix the source file |
| `no such column: BR03` | Text without quotes | Write `'BR03'` |
| Empty result from `SUM` | No row matched, often a misspelled value | Check the text in quotes |
| Rows in the wrong order | Sorted by a different column | Name the sort column in the question |

## 11. Practical exercise
Five SQL questions on the movement ledger: 5 of 5 correct results. Eight queries on `stock_snapshot`: all
run with the expected row counts.

## 12. Knowledge check
- `COUNT` against `SUM`: mixed up once, because of the Arabic wording; correct afterwards.
- Filters and calculated columns: written alone.
- Purpose of `DROP` and original against copy: needed several explanations; closed with the delete and
  reload demonstration.
- Open: choosing the right column in `WHERE`, and exact text values (`Personal care`, not `Personal_care`).
- pandas: its role in the load script is clear; reading pandas code still needs practice.

Teaching note: write every task in English first, as in a real assessment, with the exact columns, filter
and sort order. Then explain it in Egyptian Arabic.

## 13. Git commit instructions

```powershell
git status
git add <Day 5 files>
git commit -m "feat: add day 5 sqlite load script and first queries"
git push
```

## 14. Completion checklist
- [x] Code runs
- [x] Tests pass (11 of 11)
- [x] Exercise done
- [x] Commit pushed
- [x] PROGRESS_TRACKER.md updated

## 15. Next lesson preview
Day 6: what a good dataset needs (keys, dates, relationships), Git branches, and the first part of the
data generator.
