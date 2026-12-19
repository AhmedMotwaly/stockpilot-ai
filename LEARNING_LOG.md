# Learning log

A short, honest note after each study day. What I did, what I learned, what confused me.
Newest entry on top.

Since D-038 (18 Dec 2026) every entry also records each task with its level:

- **Independent:** solved without hints.
- **With hints:** solved after one or more steps of the hint ladder.
- **Full solution:** the solution was shown, then rewritten from memory.

Only Independent counts towards a gate. Recall checks are recorded the same way.

Entry format from Day 8:

```
## Day NN, date: gates P_, S_, Y_

| Task | Gate | Level | Note |
|---|---|---|---|

**Recall check:** questions and levels
**What I learned:**
**What confused me:**
```

## Day 8, 18 to 19 Dec 2026: gates P1, S1, Y1

| Task | Gate | Level | Note |
|---|---|---|---|
| Y1 exercise 1: stock value of one item (practice/y1_stock_value.py) | Y1 | Independent | Variables, multiplication, print |
| Y1 exercise 2: stock value and days of cover for two items, plus total (practice/y1_ex2.py) | Y1 | With hints | Total stock value 2205.0 |
| Y1 gate problem | Y1 | With hints | Gate not passed |
| P1 standard deviation walkthrough in Excel (practice/p1_demand_variation.xlsx) | P1 | With hints | Mean, standard deviation, coefficient of variation |
| P1 explanation: which item is more variable and why it matters | P1 | With hints | |
| P1 gate problem: supplier example | P1 | Independent | Gate passes only after the recall check at the next session |
| S1 whole-table COUNT, SUM, AVG, MIN, MAX with predictions | S1 | Independent | Predicted 154.35, SKU0013 at 0 units, SKU0004 at 900 units before running |
| S1 GROUP BY with aggregates by category | S1 | Independent | Self-corrected a missing COUNT; Kitchen count predicted 4, corrected to 3 |
| S1 gate attempt, question 1 (needed WHERE) | S1 | Full solution | Gate set before WHERE was taught; gate postponed and WHERE taught step by step |
| WHERE ladder: typed examples, fill in the blank (avg_daily_demand = 0 gives 2), > 5 gives 6 and >= 5 gives 7 | S1 | With hints | Predictions right; SKU0010 sells exactly 5.0, so > and >= differ |
| WHERE with GROUP BY: own query on_hand_units < 100 by category | S1 | With hints | Predicted Toys 3 and that no category disappears; both right |
| StockPilot report database/queries/inventory_health_summary.sql, R1 to R5 | S1 | With hints | Six queries written into the project file; first run printed nothing because every query sat on a comment line |
| StockPilot report R6: fast movers for the branch | S1 | With hints | First version grouped by category (5 rows summing to 7); fixed after one question to a single row, 7 |
| Interview: explain the report, R5 against R6, and the two zero-demand items | S1 | Accepted | Check transaction history; no history suggests a new item, history with no recent sales suggests dead stock (return to vendor or clearance); count the items to confirm the system quantity |

**Recall check:** not run as a separate block in this session.
**What I learned:** demand variation (mean, standard deviation, coefficient of variation) as the input to safety
stock; SQL aggregates on the whole table and by category; WHERE as a filter; > against >=; a category with no
rows left after WHERE disappears instead of showing 0; a line that starts with -- is a comment and does not run.
**What confused me:** the S1 gate came before WHERE was taught and felt like an exam, not a lesson. WHERE was then
taught from zero.

## Diagnostic, 18 Dec 2026 (no notes, no hints)

| Task | Area | Level | Note |
|---|---|---|---|
| Print each sku_id from a list of dictionaries | Python | Not able | Printed the literal text "sku_id" |
| Print the first sku_id from rows | Python | Not able | Typed "SKU0101" by hand instead of reading rows[0]["sku_id"] |
| Items in the Toys category | SQL | Independent | SELECT with WHERE |
| Stock value by category, highest first | SQL | Independent | GROUP BY, SUM, ORDER BY alias; same question as Day 6 |
| Count non-moving items per category | SQL | Partial | WHERE and GROUP BY right; showed avg_daily_demand instead of COUNT(*) |
| Total units for Kitchen | Excel | Partial | =SUM(E2:E4): right number (555) from a hand-picked range; SUMIF not used |
| Reorder point with lead time 7 and safety stock 20 | Excel and planning | Not known | Answer: =G2*7+20 = 76 |
| Forecast next week from 10, 12, 8, 14 | Planning | Not known | Naive 14; 4-week moving average 11 |
| ABC analysis | Planning | Not known | |
| Service level 95 percent | Planning | Not known | First time heard |

**What this showed:** reading code for six days did not build the ability to write it. SQL written by hand did
stick. Inventory planning concepts are new; earlier experience is inventory control and operations.
The programme was redesigned on the same day (D-038).

## Day 1 — 23 Nov 2026

**Topics:** SCOR model (7 processes), where inventory control sits, PowerShell basics,
Python virtual environment, first Git commands, GitHub.

**What I did:**
- Learned the SCOR model and that inventory control lives mainly in the Plan process.
- Created and activated a Python virtual environment (`.venv`).
- Turned the project folder into a Git repository (`git init`).
- Made my first commit and pushed the project to GitHub.
- Installed GitHub CLI (`gh`) and logged in.
- Repository is live: https://github.com/AhmedMotwaly/stockpilot-ai

**What I learned:**
- `git config <key>` reads a value; `git config <key> "<value>"` sets it.
- `.gitignore` keeps `.env`, `.venv/`, the database and generated data out of GitHub.
- The difference between `.git` (the repository engine) and `.venv` (the local Python box).
- `core.autocrlf=true` handles Windows line endings.

**Problems and fixes:**
- The first `venv` creation was interrupted and left half-made. Fix: delete `.venv` and recreate it.
- `gh` was not recognised after install. Fix: it needs a full VS Code restart (or add its folder to PATH for the session).
- A stray file `how --stat HEAD` was created by a mistyped command and removed before committing.

**Questions for next time:**
- (write any question here)

**Confidence today (1-5):** 
- 2 (As I feel I learned nothing in Supply Chain yet, most of the lessons focused in Github!!)