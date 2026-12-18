# Day 3, 1 to 2 Dec 2026: Inventory KPIs, lists, dictionaries and the csv module

Day 3 ran over two sessions. The first attempt was too dense, so the teaching style changed
and the technical block was restarted from the beginning (see section 12). All numbers are simulated.

## 1. Learning objectives
- Define inventory turnover, days of inventory, availability and stock record accuracy, and say why
  a ratio must be recalculated from totals and never averaged.
- Read Python lists, indexing from zero, `for` loops over a list, running totals, dictionaries,
  `csv.DictReader`, and the conversion of text to numbers with `int()` and `float()`.
- Read a 20-row CSV file and print each SKU's stock value, the total stock value, and days of cover.
- Guard a division so that a zero divisor cannot stop the script.

## 2. Previous knowledge required
- Day 2: variables, `int` and `float`, `if / elif / else`, `for` loops, `src/utils/stock_status.py`.

## 3. Supply chain explanation (45 min)

Business problem: the finance director says too much cash is tied up in stock, while store managers
say they keep running out. Both are usually true at the same time, because the money is in the wrong SKUs.
Four KPIs settle the argument.

**Inventory turnover** (BR-10) = cost of goods sold / average inventory value at cost.
Always at cost, never at selling price. Always average inventory, not closing inventory, because
closing stock after a selling season flatters the number.

Worked example, whole chain, 12 months: COGS 4,800,000 EUR; inventory at cost 420,000 opening and
380,000 closing, so average 400,000. Turnover = 4,800,000 / 400,000 = 12.0.

**Days of inventory** (BR-11) = 365 / turnover = 365 / 12 = 30.4 days. Same fact in a different unit.
Turnover is for comparing periods; days are for explaining to people outside inventory.

**The aggregation trap.** The chain figure of 12.0 hides the problem. Split by category:

| Category | COGS | Average inventory | Turnover | Days |
|---|---|---|---|---|
| Electronics accessories | 1,800,000 | 90,000 | 20.0 | 18.3 |
| Personal care | 600,000 | 25,000 | 24.0 | 15.2 |
| Stationery | 200,000 | 15,000 | 13.3 | 27.4 |
| Toys | 100,000 | 10,000 | 10.0 | 36.5 |
| Kitchen | 1,200,000 | 150,000 | 8.0 | 45.6 |
| Home | 900,000 | 110,000 | 8.2 | 44.6 |
| Total | 4,800,000 | 400,000 | 12.0 | 30.4 |

Kitchen and Home hold 260,000 EUR, which is 65 percent of all inventory cash, at about 45 days of inventory,
while Personal care and Electronics accessories run at 15 to 18 days of inventory. This is a question to
investigate, not a conclusion: before changing inventory investment by category, check availability, service
targets and lead times for each category, which this table does not show. (Corrected 18 Dec 2026, D-038: the
earlier text said "days of cover" and "move stock between categories"; days of inventory is a value and COGS
measure, and the data does not support the move.)

The turnover column must not be averaged: (20.0 + 24.0 + 13.3 + 10.0 + 8.0 + 8.2) / 6 = 13.9, which is
not 12.0. A ratio is recalculated from the totals of the numerator and denominator. This is a common
interview trap.

**Availability.** Three definitions that give different answers for the same week:
- In-stock rate: 500 SKUs x 10 stores x 30 days = 150,000 SKU-store-days; 6,000 at zero stock gives
  96.0 percent. Weighted by demand it can be lower when the fastest movers are the ones that run out; the
  demand-weighted figure needs the demand of each SKU-store-day and cannot be calculated from the numbers
  above. Always ask whether an availability figure is demand-weighted. (Corrected 18 Dec 2026, D-038: the
  earlier text gave "about 91 percent" as if it followed from these numbers.)
- Line fill rate: 1,150 of 1,250 requested lines shipped complete = 92 percent.
- Order fill rate: 180 of 240 orders complete = 75 percent. Order fill is usually lower than line fill for
  multi-line orders, but not always: with single-line orders the two are equal. If each line failed
  independently, a 10-line order at 92 percent line fill would arrive complete 0.92 to the power of 10, about
  43 percent of the time; in practice failures are often linked (one supplier, one truck), so this is a rough
  guide. (Corrected 18 Dec 2026, D-038: the earlier text said "always lower".) This is how a supplier can advertise 98 percent service
  while the receiving bay is full of short deliveries.

**Stock record accuracy.** This KPI gates the other three, because every calculation in this project
reads `on_hand_units`. Count 300 SKU-locations, 270 match exactly: 90 percent by location. System total
42,000 units with 1,800 units of absolute difference: 95.7 percent by unit.

Never measure accuracy net. SKU A +40 and SKU B -38 give a net of +2 but a gross of 78. The net figure
says the records are nearly perfect while one SKU will trigger a pointless order and the other will hit
an invisible stockout. **Phantom inventory** is stock the system believes exists but which is not there;
the reorder point never fires, so the shelf empties silently.

Ahmad's own example: at a previous employer, counts were judged on total physical value with a tolerance
of about +/- 500 OMR against roughly 900,000 OMR. Around 1,000 of 6,000 SKUs could carry variances while
the net discrepancy stayed inside tolerance. He calls this fake accuracy, and it is exactly the netting
trap above.

**The diagnostic grid.** Pair one cash KPI with one customer KPI:

| | Low availability | High availability |
|---|---|---|
| High turnover | Too lean; service pays for the cash saving | Good; protect it |
| Low turnover | Wrong mix. Most common and most expensive | Overstocked |

"High" and "low" need a target or a benchmark for the category; the grid gives a hypothesis to check, not a
verdict. (Added 18 Dec 2026, D-038.)

**Days of cover** (BR-13) is the per-SKU version in units: on hand / average daily demand. Example:
900 units at 5 per day = 180 days. With a 120-day limit, excess = 900 - (120 x 5) = 300 units,
and at 2.40 EUR that is 720 EUR of excess value. Days of inventory uses money; days of cover uses units.

## 4. Technical explanation (75 min)

Six concepts, each taught as: meaning, why the project needs it, a warehouse example, three to five
lines of code, a line-by-line walkthrough, the expected output, one question.

1. **List** — several values in one name, kept in order: `on_hand = [400, 35, 120]`. Square brackets.
   Access by position with an index, and **the index starts at zero**, so `on_hand[0]` is 400 and
   `on_hand[2]` is 120. `len(on_hand)` is 3, so the last index is always `len - 1`.
   A list is the count sheet; it is what lets the same code serve 3 SKUs or 500.
2. **`for` loop over a list** — `for units in on_hand:` walks the list and puts each value in `units`.
   No index is needed, which removes a whole class of mistakes. Indentation marks the lines that repeat,
   exactly like indented sub-steps inside an SOP step.
3. **Running total** — set the total to zero before the loop, add inside it, print after it:
   `total = total + units`. This is the calculator in your hand during a count. `=` means "store in",
   not "equals". Every KPI later in the project is this pattern.
4. **Dictionary** — one SKU as a card of name-and-value pairs, in curly brackets:
   `{"sku_id": "SKU0001", "on_hand_units": 400, "unit_cost": 2.40}`. Access by name,
   `row["unit_cost"]`, not by position. Text values are quoted, numbers are not. Reading by name
   survives a change in column order; reading by position does not.
5. **Reading a CSV** — `import csv`, then
   `with open(path, newline="", encoding="utf-8") as f:` and `reader = csv.DictReader(f)`.
   `with` closes the file afterwards on its own. `DictReader` takes the first line as the column names
   and turns every later line into a dictionary, so the header row is not returned as data:
   a 21-line file yields 20 rows.
6. **Text to number** — the csv module returns every value as text, so `row["on_hand_units"]` is
   `"400"`, not `400`. Convert with `int()` for whole numbers and `float()` for numbers with decimals.
   This is the single most dangerous point in the lesson, because `"400" * 2` does not raise an error:
   it returns `"400400"`. The script runs and the report is wrong. It is the same problem as a report
   whose numbers arrive in Excel as text and refuse to sum.

Seventh concept, added for the build: **guard a division**. `avg_daily_demand` is 0 for two SKUs, and
dividing by zero raises `ZeroDivisionError` and stops the script at row 16, so rows 17 to 20 are never
calculated. The guard is `if demand > 0:` before the division, with `else:` reporting `NO DEMAND`.

The error is a message from the warehouse, not a defect in the code: stock with no demand is dead or
slow-moving stock, its true days of cover is infinite, and its remedy is markdown or return,
not replenishment. Writing a large number in its place would be dishonest.

## 5. Practical demonstration
Count sheet of three shelves (400, 35, 120) traced through a running total: 0, then 400, then 435,
then 555, printed once at the end.

## 6. Step-by-step implementation (90 min)
1. Folder: `C:\Users\vanta\StockPilot-AI`.
2. Terminal: PowerShell.
3. Files: `data/sample/day03_stock_sample.csv` (20 SKUs for store BR03),
   `scripts/practice/day03_stock_value.py`.

## 7. Complete code
`scripts/practice/day03_stock_value.py` — reads the sample file, converts the number columns,
prints one line per SKU with its stock value and days of cover, keeps a running total, and prints
the total once after the loop. 13 lines of code; no functions, since functions had not been taught.

## 8. PowerShell commands

```powershell
.\.venv\Scripts\python.exe scripts\practice\day03_stock_value.py
```

Runs the script against the sample file. Must be run from the project folder, or the relative path
in `CSV_PATH` will not resolve and Python raises `FileNotFoundError`.

## 9. Expected output

```
SKU UNITS COST VALUE DAYS OF COVER
SKU0001 400 2.4 960.0 50.0
SKU0002 35 14.5 507.5 23.3
SKU0003 120 3.1 372.0 20.0
SKU0004 900 1.8 1620.0 300.0
SKU0005 260 2.25 585.0 21.7
SKU0006 18 22.0 396.0 9.0
SKU0007 40 11.75 470.0 80.0
SKU0008 75 4.2 315.0 75.0
SKU0009 22 9.8 215.6 27.5
SKU0010 150 2.95 442.5 30.0
SKU0011 210 1.65 346.5 23.3
SKU0012 12 18.4 220.8 20.0
SKU0013 0 2.1 0.0 0.0
SKU0014 300 0.85 255.0 30.0
SKU0015 180 1.2 216.0 45.0
SKU0016 45 6.3 283.5 NO DEMAND
SKU0017 25 6.0 150.0 NO DEMAND
SKU0018 60 12.9 774.0 24.0
SKU0019 95 5.4 513.0 190.0
SKU0020 140 3.35 469.0 46.7
---
Total stock value (EUR): 9111.4
```

Reading the two columns together, for store BR03:

| Signal | SKU | Figures |
|---|---|---|
| Out of stock now | SKU0013 Shampoo 400ml | 0 units, 7 per day, 0.0 days of cover, 0.00 EUR of value |
| Close to stockout | SKU0006 Wireless earbuds | 18 units, 9.0 days, and the most expensive unit cost in the file |
| Excess over the 120-day limit | SKU0004 Phone case | 300 days; 540 units excess; 972.00 EUR |
| Excess over the 120-day limit | SKU0019 Plush bear | 190 days; 35 units excess; 189.00 EUR |
| Dead stock, no demand | SKU0016, SKU0017 | 283.50 + 150.00 = 433.50 EUR |

Excess plus dead stock is 1,594.50 EUR, which is 17.5 percent of the 9,111.40 EUR held in the store,
at the same time as one SKU is already out of stock and another has nine days left. The problem is the
distribution of the stock, not its size. Note also that the cheapest unit cost in the file, 1.80 EUR,
holds the largest amount of money, 1,620 EUR or 18 percent of the total, because the quantity is 900:
a cheap SKU in volume ties up more cash than an expensive SKU in small numbers.

The script produces a report, not a decision. No purchase orders, no supplier contact; a person
approves every proposal.

## 10. Common errors and solutions

| Error message | Cause | Fix |
|---|---|---|
| `IndentationError` | Wrong number of leading spaces | Four spaces per level, consistently |
| `KeyError: 'sku'` | Column name misspelled | The column is `sku_id`; check the header row |
| `TypeError: can't multiply sequence by non-int` | Multiplying text by text | Convert with `int()` or `float()` first |
| `ValueError: invalid literal for int()` | `int("2.40")` | Use `float()` for values with a decimal point |
| `ZeroDivisionError: division by zero` | `avg_daily_demand` is 0 | Guard with `if demand > 0:` before dividing |
| `FileNotFoundError` | Script run from another folder | Run from the project folder |
| No error, but the total is wrong | Text concatenated instead of added or multiplied | Hand-check a sample of rows against the output |

## 11. Practical exercise (30 min)
Hand-check the first three SKUs against the printed output: 400 x 2.40 = 960.00, 35 x 14.50 = 507.50,
120 x 3.10 = 372.00, total 1,839.50. Ahmad's figures matched the script exactly, which is the Day 3
completion criterion. Two further checks: 400 / 8 = 50.0 days, and 95 / 0.5 = 190.0 days — dividing by
a number below 1 increases the result, which is easy to get wrong in your head.

## 12. Knowledge check
- Index: `on_hand[2]` on `[400, 35, 120]` prints 120. Correct.
- Loop: `units` on the second pass is 35. Correct.
- Running total: `total` after the second pass is 435. Correct.
- Dictionary: `row["unit_cost"]` gives 2.40, printed by Python as `2.4`. Correct.
- CSV: a 21-line file prints 20 lines, because the header row becomes the column names. Correct.
- Conversion: `unit_cost` needs `float()`, not `int()`, because the value has decimals. Correct.
- Guard: the SKUs that print `NO DEMAND` are SKU0016 and SKU0017. Correct, with a note that SKU codes
  in this file have four digits, not five, and must be written exactly.

Teaching-style change made on Day 3, at Ahmad's request: explanations in simple Egyptian Arabic in the
session, one concept per response, the seven-step sequence above, and a wait for his answer before
moving on. Everything written into this repository stays in English, because recruiters may read it.

## 13. Git commit instructions

```powershell
git status
git add data/sample/day03_stock_sample.csv scripts/practice/day03_stock_value.py docs/lessons/day-03.md PROGRESS_TRACKER.md
git commit -m "feat: add day 3 csv stock value and days of cover script"
git push
```

`git status` lists what changed. `git add` stages only the Day 3 files. `git commit` records them with
a message in the agreed format. `git push` sends the commit to GitHub.

## 14. Completion checklist
- [x] Code runs
- [x] Tests pass (no test suite yet; the hand check is the test on Day 3)
- [x] Exercise done
- [ ] Commit pushed
- [ ] PROGRESS_TRACKER.md updated

## 15. Next lesson preview
Day 4: functions and files in depth, plus the supply chain block on demand patterns. Functions are the
next technical concept, taught the same way; the two long files from the first Day 3 attempt
(`day03_lists_dicts.py`, `day03_read_csv.py`) are still uncommitted and will be either rewritten in
that style or deleted.
