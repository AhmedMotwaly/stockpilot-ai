# Day 4, 3 to 5 Dec 2026: Master data, data quality, exceptions, first pandas steps, profiling script

Day 4 ran over three sessions. The supply chain block went deep, using Ahmad's own experience from a
previous retail employer. The technical block covered exceptions and first pandas steps, then moved to the build; pandas itself did not
click yet and will be re-taught (see section 12). All numbers are simulated.

## 1. Learning objectives
- Tell master data, transaction data and state apart, and explain why one master error multiplies.
- Name the six data quality dimensions and test which one a problem belongs to.
- Explain why totals hide errors, and why checks must run at the lowest grain.
- Read `try` / `except` and say what runs when a line fails.
- Read a CSV file with pandas and check it with `head()` and `info()`.
- Run a profiling script that reports planted problems without changing the data.

## 2. Previous knowledge required
- Day 3: lists, dictionaries, `csv.DictReader`, `int()` and `float()`, guarding a division.

## 3. Supply chain explanation

Business problem: every forecast, reorder point and KPI in this project reads the data. If the data is
wrong, every output is wrong, and nobody notices because the numbers look normal.

**Three kinds of data.**
- Master data describes a thing and rarely changes: `product_name`, `pack_size`, `unit_cost`.
- Transaction data records an event that happened once: a sale, a receipt, an adjustment, a transfer.
- State is the result of the transactions at one moment: `on_hand_units`, stock value.

A master error multiplies into every transaction and report. A unit cost keyed as 24.00 instead of 2.40
for one SKU raised the stock value of the 20-SKU sample from 9,111 to 17,751 EUR.

**The system is blind.** It uses the master values for ordering and for receiving. A wrong `pack_size`
creates a wrong order, and the truth only shows on the shelf. Receiving controls seen in practice:
receipt tolerance (Oracle EBS accepted over and under receipts; Oracle SIM blocked over-receipt), ASN,
three-way match (PO, receipt, invoice), and a named data owner (the purchase specialist fixes the item
master). An after-the-fact PO, raised after the goods arrived, is a red flag.

**Six data quality dimensions** and a three-question test, asked in order:

| Question | Dimension |
|---|---|
| Is the cell empty? | Completeness |
| Is the value visibly wrong without leaving the desk (breaks a rule)? | Validity |
| Does it look fine but differ from reality (shelf, invoice)? | Accuracy |
| Is the same record there twice? | Uniqueness |
| Do two records disagree? | Consistency |
| Is it out of date? | Timeliness |

Name the dimension of the cause, not of the symptom: a missing transfer transaction is Completeness, even
though the visible symptom is two branches that disagree. Reference data turns Accuracy problems into
Consistency problems that code can detect. Placeholder values (9999, 0.01, 1900-01-01) are hidden
Completeness problems.

**Error direction.**

| Error | Effect |
|---|---|
| System above shelf | No reorder; hidden stockout (phantom stock) |
| System below shelf | Unneeded reorder; excess |
| Stale data | Direction unknown |

**Netting hides errors.** It appeared three times on Day 4:
1. A count judged on total value within +/- 500 OMR while about 1,000 SKUs carried variances.
2. A transfer that was never posted: branch 1 at -1, branch 2 at +1, company total 0.
3. Ahmad's correction: a sale posted against the available bucket while the unit was on display gives
   available -1 and display +1, so total on hand is 0. A negative-stock check on the total sees nothing.

Rule: run every check at the lowest grain in the data (per SKU, per branch, per stock bucket).

**Seven failure points** discussed from practice: item set-up, PO, receiving, transfers (the largest
unsolved one: cross-branch sales depending on an email that gets forgotten), POS (a wrong in-house
barcode label), returns (supplier refusal of customer-damaged returns, later fixed with an SOP) and counts.
Ahmad's fix for transfers: sell where the stock is, so one event creates one transaction. The trade-off is
the salesperson's commission, which must be credited by a separate rule, or the SOP will be bypassed.
Incentives that reward the wrong behaviour break procedures.

**Controls.** Preventive controls stop an error before it enters (maker-checker, input rejection, SOP).
Detective controls find it afterwards (counts, daily exception reports, profiling). Faster detection
costs less: one missed transfer found on day 1 instead of day 30 avoids 29 days of wrong decisions.

## 4. Technical explanation

1. **Exceptions.** A line Python cannot execute raises an exception and stops the whole script.
   `try` holds the risky step; `except` holds plan B. Anchor used: the receiver calls the purchase
   specialist (try); if unreachable, does not receive (except); the driver is thanked either way (code
   after the block always runs). If a line inside `try` fails, the rest of the `try` block is skipped.
   Common types: `ValueError` (`int("12 pcs")`), `FileNotFoundError`, `KeyError` (wrong column name),
   `TypeError` (`"400" + 12`), `ZeroDivisionError`.
   `try` / `except` only catches what Python cannot do. `int("-5")` works, so business rules such as
   "stock is 0 or more" need an explicit `if`.
2. **pandas.** Python is the language; pandas is a library written in Python for tables, as Excel is a
   program that runs on Windows. `pd.read_csv` reads a file into a DataFrame; `head(n)` shows the first
   rows; the left-hand index starts at 0 and is not in the file.
3. **`info()`.** Shows row count, non-null count and type (dtype) per column. Non-null below the row
   count means empty cells (Completeness). A number column read as `str` means at least one value is not
   a number (Validity).
   Danger: pandas does not crash on `"12 pcs"`. It reads the whole column as text, and `.sum()` returned
   `40012 pcs120` instead of 532. A wrong number that looks normal is more dangerous than one that does not.
4. **JSON.** A file format for named values, written almost exactly like a Python dictionary. `null` in
   JSON is `None` in Python. The profiling report is saved as JSON so another program, later the AI
   analyst, can read it.

## 5. Practical demonstration
- `scripts/practice/day04_exceptions.py`: a count of `"12 pcs"` is caught and the script continues.
- `scripts/practice/day04_pandas_intro.py`: `read_csv`, `len`, `head(3)` on the Day 3 sample.
- `scripts/practice/day04_pandas_info.py`: `info()` on a good and a bad file, and the text-sum trap.
- `scripts/practice/day04_info_missing.py`: `info()` shows 2 non-null of 3 for an empty cost.

## 6. Step-by-step implementation
1. Folder: `C:\Users\vanta\StockPilot-AI`. Terminal: PowerShell with `.venv` active.
2. `python -m pip install pandas` (pandas 3.1.2, numpy 2.4.6), then pytest 9.2.0; versions pinned in
   `requirements.txt`.
3. `data/sample/day04_planted_problems.csv`: the Day 3 sample with four planted problems.
4. `scripts/profile_stock.py`: the profiling script.
5. `tests/test_profile_stock.py`: seven tests.

## 7. Complete code
`scripts/profile_stock.py` reads a stock CSV and runs four checks:

| Function | Looks for | Dimension |
|---|---|---|
| `check_missing` | Any empty cell | Completeness |
| `check_duplicates` | The same `sku_id` and `branch_id` twice (the file's grain) | Uniqueness |
| `check_numbers`, part 1 | Text in a number column, found with `pd.to_numeric(errors="coerce")` | Validity |
| `check_numbers`, part 2 | `on_hand_units` below 0, `unit_cost` not above 0 | Validity |

It prints each problem with its CSV line number and saves the report to
`data/generated/profile_report.json` (not committed). It never changes or deletes data: it reports, and
the data owner decides. A clean result prints that it does not prove the data is correct, because
Accuracy needs a physical count.

## 8. PowerShell commands

```powershell
.\.venv\Scripts\Activate.ps1
python scripts\profile_stock.py
python scripts\profile_stock.py data\sample\day03_stock_sample.csv
python -m pytest -q
```

A new PowerShell window does not have `.venv` active. Without `(.venv)` at the start of the prompt,
`python` is the system Python and `import pandas` fails with `ModuleNotFoundError`.

## 9. Expected output

```
Profiling report (simulated data)
File: data/sample/day04_planted_problems.csv
Rows: 21
Problems found: 5

Line 6 | SKU0005 | Completeness | empty cell | column: unit_cost | value: None
Line 9 | SKU0008 | Uniqueness | duplicate sku_id + branch_id | column: sku_id, branch_id | value: SKU0008 / BR03
Line 13 | SKU0012 | Validity | not a number | column: on_hand_units | value: 12 pcs
Line 17 | SKU0016 | Validity | on_hand_units must be 0 or more | column: on_hand_units | value: -5.0
Line 22 | SKU0008 | Uniqueness | duplicate sku_id + branch_id | column: sku_id, branch_id | value: SKU0008 / BR03

Report saved to data/generated/profile_report.json
```

Four planted problems, five lines: the duplicate is shown on both lines because the script cannot know
which one is right. The clean Day 3 file gives 0 problems; zero stock (SKU0013) and zero demand
(SKU0016, SKU0017) are valid values. `pytest`: 7 passed.

## 10. Common errors and solutions

| Error message | Cause | Fix |
|---|---|---|
| `ModuleNotFoundError: No module named 'pandas'` | `.venv` not active in a new window | `.\.venv\Scripts\Activate.ps1` |
| `File not found: ...` | Wrong path or wrong folder | Run from the project folder; check the name |
| Column type `str` in `info()` for a number column | A value such as `12 pcs` | Profile before calculating |
| Total such as `40012 pcs120` | Text joined instead of added | Convert with `pd.to_numeric` and report what fails |

## 11. Practical exercise
Ahmad broke the planted file by hand: unit cost of SKU0001 set to 0, and on hand of SKU0002 changed
from 35 to 3. The script caught the zero cost (Validity) and passed the wrong quantity, because 3 is a
valid value. That error is Accuracy: it is found by a cycle count, or later by its symptom, an unneeded
reorder and excess (system below shelf). Both lines were restored afterwards.

## 12. Knowledge check
- Master, transaction or state, error direction, cause vs symptom: closed or much improved.
- try / except: first "I don't understand it at all"; after the receiving-SOP anchor, 5 of 5, then 3 of 3
  on which lines run.
- read_csv and head: 5 of 5.
- info(): reading Non-null count needed a second example.
- Validity vs Accuracy: still the main open weak spot; use the three-question test in order.

Teaching note: the easy-to-hard question sets help Ahmad think and stay in place. Open gap: pandas as a whole is not yet understood;
re-teach it from Excel equivalents (a DataFrame is a sheet, a column is a column, isna is ISBLANK).

## 13. Git commit instructions

```powershell
git status
git add <Day 4 files>
git commit -m "feat: add day 4 profiling script with planted-problem tests"
git push
```

## 14. Completion checklist
- [x] Code runs
- [x] Tests pass (7 of 7)
- [x] Exercise done
- [ ] Commit pushed
- [x] PROGRESS_TRACKER.md updated

## 15. Next lesson preview
Day 5 (DAILY_STUDY_PLAN.md). Kaggle Python lessons 5 to 7 before Day 9; 4 of 7 are done.
