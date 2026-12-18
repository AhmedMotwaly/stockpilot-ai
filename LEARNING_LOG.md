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