# Programme redesign

Status: **Approved by the learner on 18 Dec 2026** as D-038 in [DECISIONS_LOG.md](../DECISIONS_LOG.md). This file
is the reference for how the programme runs from Day 8 onwards. The files in section 11 were updated to match.

Written 18 Dec 2026, after Day 6, a learner review of the first six days, six external AI reviews and a
no-help diagnostic.

## 1. Why the programme changes

**What the learner said (18 Dec 2026).** Six days gave only basics. Domain questions and design reviews felt like
the learner teaching Claude. Nothing new was learned in supply chain. The books and MSc course material he shared
were not used to teach.

**What the diagnostic showed** (no notes, no hints, files in `practice/diagnostic/`):

| Area | Task | Result |
|---|---|---|
| Python | Print each `sku_id` from a list of dictionaries | Could not start. Printed the literal text `"sku_id"` |
| Python | Print the first `sku_id` from `rows` | Typed the value by hand instead of reading it |
| SQL | SELECT and WHERE for one category | Independent, correct |
| SQL | GROUP BY with SUM of value, sorted | Independent, correct (same question as Day 6) |
| SQL | Count non-moving items per category (new combination) | Partial: filter and grouping right, `COUNT(*)` missing |
| Excel | Total units for one category | Partial: right number, hand-picked range, no `SUMIF` |
| Excel | Reorder point with lead time and safety stock | Not known |
| Planning | Naive and moving-average forecast | Not known |
| Planning | ABC analysis | Not known |
| Planning | Service level | Not known, first time heard |

**Root causes**

1. **Passive Python.** D-028 says Claude writes all Python and the learner reads it. Reading did not build writing
   skill. The Kaggle Python certificate did not transfer to writing code from a blank file.
2. **Wrong starting point in supply chain.** The learner's 11 years are in inventory control and operations
   (counts, record accuracy, ERP transactions). The programme assumed inventory planning knowledge (service level,
   safety stock, forecasting, ABC) that he does not have, so it skipped what he needs and repeated what he knows.
3. **Progress was measured by time and files.** Days, commits and green tests were counted as learning. A
   generator written by Claude was counted as a Day 8 build.
4. **Too much per session.** One "day" covered four KPIs and six Python ideas, and stretched over six calendar days.
5. **Content errors.** The Day 3 notes contain four errors (section 10).
6. **Books not used.** They were cited for gap checks (D-032 to D-034), not taught from.

## 2. Decisions already taken by the learner (18 Dec 2026)

| Question | Decision |
|---|---|
| Study time | 6 hours per study day (was 4.5), six study days then one rest day |
| Project ownership | StockPilot is built by the learner and Claude together, aimed at impressing recruiters and being unlike other portfolio projects. No "written by Claude" labels on files |
| End date | Set by mastery, not by a fixed calendar. Claude gives an estimate and updates it |
| Track order | Inventory planning, Excel and SQL first; Python runs alongside with less time |

## 3. New rules

These replace D-028 and teaching rule 9 in [DAILY_LESSON_TEMPLATE.md](../DAILY_LESSON_TEMPLATE.md).

| # | Rule | Replaces |
|---|---|---|
| R1 | The learner writes the code: Python, SQL and Excel. Claude explains, reviews and gives hints | D-028 (Claude writes all Python) |
| R2 | Hint ladder: (1) a question, (2) the concept's name, (3) pseudocode in plain words, (4) one missing line. Full solution only after a real attempt | "Hint first, answer second" for SQL only |
| R3 | After a full solution, the learner closes it and writes it again from memory in the same session | Nothing |
| R4 | Each task is recorded as **Independent**, **With hints** or **Full solution**. Only Independent counts as mastered | Task done = learned |
| R5 | A skill passes its gate when the learner solves a **new** problem (not the taught example) independently, explains it, and passes the recall check at the next session | Moving on when the day's time ends |
| R6 | Every session starts with a 10-minute recall check on earlier skills, without notes | Nothing |
| R7 | One objective per session block. No more than one new concept at a time | Several concepts per block |
| R8 | Every supply chain concept is taught from a named chapter of the learner's books (section 6) | Optional reading only |
| R9 | No conclusion stronger than the data. Assumed numbers are labelled as assumptions | Nothing |
| R10 | No change to the plan during a session. Ideas go to a backlog, reviewed at the weekly review | Changes in the middle of a day |
| R11 | The project is co-built (section 7). Project progress and the learner's skill gates are recorded separately: code Claude wrote counts for the project, and counts for the learner's skills only when he can explain it | Generator counted as the learner's Day 8 build |
| R12 | Git and the tracker take 15 minutes at the end. They are not evidence of learning | 30-minute review block |

## 4. Learning cycle for each concept

1. **Understand:** plain explanation in Egyptian Arabic, starting from a store or warehouse situation, with the book
   chapter named.
2. **See:** one small worked example. Every symbol explained.
3. **Predict:** the learner predicts the result before it runs. Data is shown first.
4. **Practice:** three to five graded exercises, easy to hard, written by the learner.
5. **Apply:** a new problem, different from the example, written from a blank file or blank cell.
6. **Verify:** compare with a hand calculation; for Python, a test the learner writes.
7. **Retain:** recall check at the next session and again one week later.

## 5. Session format (360 minutes)

| Block | Minutes | Content |
|---|---|---|
| Recall check | 15 | Earlier skills, no notes. Results recorded |
| Inventory planning and Excel | 100 | One planning concept from the book, calculated by the learner in Excel |
| SQL | 50 | One SQL skill, practised on stock data |
| Python | 90 | One Python skill from zero, written by the learner |
| Independent task | 30 | One new problem that combines today's skills. No hints for the first 15 minutes |
| StockPilot build | 60 | Joint build (section 7): the learner decides and writes his part, Claude builds the rest, the learner reviews and explains it |
| Log and Git | 15 | Mastery record, LEARNING_LOG entry, commit |

A 10-minute break after each block is outside the 360 minutes. New concepts are limited to one per track per
session; the extra time goes to practice, not to more new material, because six hours of new material at once is
not retained.

If a skill is not passed, the next session repeats it with new exercises. The block is not skipped because time ran out.

## 6. Tracks and skill gates

Each line is one gate. Pass criterion for every gate: rule R5.

### Track P: Inventory planning with Excel

| Gate | Skill | Learner task (new problem) | Source |
|---|---|---|---|
| P1 | Average demand and its variation | Daily sales of 3 items: average and standard deviation with `AVERAGE` and `STDEV.S`; say which item is more variable and why it matters | Chopra 12.2 |
| P2 | Service level: cycle service level and fill rate | Explain both for one item; compute fill rate from given shortages | Chopra 13.1; Vandeput, *Inventory Optimization* 4.1, 7.1 |
| P3 | Safety stock | Safety stock for 5 items at 90, 95 and 99 percent with `NORM.S.INV` | Chopra 12.3, Appendix 12B; Vandeput, *Inventory Optimization* 4.2 to 4.3 |
| P4 | Reorder point and lead time | Reorder point for 5 items; flag which need an order today | MSc OIM course book 5.2; Chopra 12.3; Vandeput, *Inventory Optimization* ch. 3 |
| P5 | Inventory policies | Choose continuous review or periodic review for 3 situations and justify | Vandeput, *Inventory Optimization* ch. 1 and 5 |
| P6 | Order quantity: EOQ and cycle inventory | EOQ for 3 items; effect of doubling order cost | Chopra 11.3; MSc OIM 5.1; Vandeput, *Inventory Optimization* ch. 2 |
| P7 | ABC and XYZ classification | Classify 20 items with cumulative percentage in Excel | No full chapter in the learner's books; standard method, stated as such |
| P8 | Simple forecasts: naive and moving average | Forecast 4 items in Excel | Vandeput, *Data Science for Supply Chain Forecasting* ch. 1; Chopra 7.5; MSc OIM 2.3 |
| P9 | Forecast error: bias, MAE, MAPE, RMSE | Compare two forecasts and choose one, with reasons | Vandeput, *Data Science for Supply Chain Forecasting* ch. 2; Chopra 7.6; MSc OIM 2.4 |
| P10 | Exponential smoothing | Simple and trend smoothing in Excel; choose alpha | Vandeput, *Data Science for Supply Chain Forecasting* ch. 3 and 5; Chopra 7.5 and 7.7 |
| P11 | Inventory KPIs, corrected | Turnover, days of inventory versus days of cover, availability, fill rates, accuracy, from raw data | Chopra ch. 13; corrected Day 3 notes |
| P12 to P33 | Profit measures, business terms, procurement, the D-032 to D-034 topics, product life cycle, category portfolio | See DAILY_STUDY_PLAN.md | Named chapters, MSc course units and course material in DAILY_STUDY_PLAN.md (D-039) |

Excel skills are taught inside these gates when they are needed: `SUMIF` and `SUMIFS`, `COUNTIF`, `AVERAGEIF`,
absolute references, `IF`, `XLOOKUP`, pivot tables, `NORM.S.INV` and charts.

### Track S: SQL

| Gate | Skill | Learner task |
|---|---|---|
| S1 | `COUNT`, `AVG`, `MIN`, `MAX` with and without `GROUP BY` | Five questions on stock_snapshot |
| S2 | `HAVING` versus `WHERE` | Categories above a value threshold |
| S3 | `CASE` | Label items OK, REORDER or STOCKOUT in SQL |
| S4 | `JOIN`, including the fan-out trap | Join stock with products and suppliers; detect a doubled total |
| S5 | Subqueries and CTEs | Items above their category average |
| S6 | Window functions | Rank items in each category; running total for ABC |
| S7 | Dates | Weekly sales, last 28 days |

Source: Kaggle Intro to SQL and Advanced SQL (free), SQLite documentation.

### Track Y: Python from zero

| Gate | Skill | Learner task (blank file) | Source |
|---|---|---|---|
| Y1 | Values, variables, arithmetic, `print` with variables | Stock value of one item | McKinney, *Python for Data Analysis* 2.3 |
| Y2 | Text versus numbers; `int()` and `float()` | Convert values read as text, then calculate | McKinney 2.3 |
| Y3 | Lists and index | Quantities of 5 items; first, last, total | McKinney 3.1 |
| Y4 | Dictionaries and keys | One item as a dictionary; read and change fields | McKinney 3.1 |
| Y5 | `for` loops and running totals | Total stock value of a list of items | McKinney 2.3 |
| Y6 | `if`, `elif`, `else` | OK, REORDER, STOCKOUT for each item | McKinney 2.3 |
| Y7 | Functions: parameters and `return` | `stock_value()` and `days_of_cover()` with zero-demand handling | McKinney 3.2 |
| Y8 | List of dictionaries as a table | The diagnostic task, from a blank file | McKinney 3.1 |
| Y9 | Reading a CSV with `csv.DictReader` | Stock report from the 20-row sample | McKinney 3.3 |
| Y10 | Errors and `try`/`except`; bad data | Report rows with empty or negative values | McKinney 3.3 |
| Y11 | Writing tests with pytest | Five tests for the learner's own functions | pytest documentation |
| Y12 | pandas basics | Repeat Y9 with pandas; compare results | McKinney ch. 5 and 6.1 |

Optional Arabic reference: *البرمجة بلغة بايثون* (in the learner's Digital Books folder). Contents not yet checked
by Claude.

### Later stages (goals kept from MASTER_PROGRAMME.md, re-ordered behind the gates)

1. **Planning engine in Python.** Needs P1 to P7 and Y1 to Y11. The learner writes safety stock, reorder point, EOQ
   and ABC functions with his own tests (DEL-11 to DEL-14).
2. **Forecasting module and Project 3.** Needs P8 to P10 and Y12 (DEL-15, DEL-16, DEL-19).
3. **Power BI dashboard.** Needs S1 to S6 and P11 (DEL-09, DEL-10).
4. **Application, AI briefing and agent.** Unchanged goals and rules (no invented numbers, evidence records, mock
   provider, human approval), started only when the stages above pass.
5. **Portfolio and career preparation.**

### What is kept from earlier agreements

The redesign changes **how and in what order** the learner learns. It does not drop the project or the portfolio.

| Earlier agreement | Status after the redesign |
|---|---|
| Three projects: StockPilot AI, Power BI dashboard, forecasting case study | Kept, same scope |
| Deliverables DEL-01 to DEL-34, including the portfolio website (D-031) | Kept. DEL-01 to DEL-03 done. The others are due when their gates pass, not on fixed days |
| Project rules: synthetic data, Python calculates, evidence records, human approval, mock provider (D-022) | Kept unchanged |
| Data design: DATA_DICTIONARY.md, BUSINESS_RULES.md, D-035 to D-037 (subcategories, procurement data) | Kept unchanged |
| Extra supply chain topics (D-032 to D-034): omnichannel, supply chain finance, warehouse KPIs, DRP, S&OP, network design, bullwhip, Lean and Six Sigma, Kraljic, linear programming, project management | Kept as Track P gates P19 to P31, each from a named book chapter |
| Procurement (D-027, D-037): procure to pay, three-way match, purchase price variance, supplier fill rate and OTIF, price breaks, TCO, Kraljic, backup suppliers, 3PL, negotiation, freight, Incoterms, customs, landed cost; procurement data in generator v2 | Kept as Track P gates P14 to P18; the data stays in generator v2 (stage A) |
| Business terms (D-037): retail profit measures built into the project (gross and net margin, markup, break-even, GMROI, sell-through); Shark Tank investor terms explained (valuation, equity, royalty deal, burn rate, runway, CAC, LTV, EBITDA, run rate) | Kept as Track P gates P12 and P13 |
| Language (D-030): Egyptian Arabic in sessions, English in the repo | Kept |
| Certificates (D-029) | Kept. Kaggle Python earned. The rest are taken when their track reaches them |
| Name spelling Ahmed Motwaly, CV facts from CAREER_ROADMAP.md section 3 | Kept |
| Superseded | D-028 (Claude writes all Python) and the fixed day-by-day calendar only |

## 7. StockPilot: a joint build

StockPilot is built by the learner and Claude together, at professional quality from the start. It is not held back
to the learner's current Python level.

**Who does what**

| The learner | Claude |
|---|---|
| Owns the business logic: which problems the tool solves, the rules, thresholds and what a planner sees | Builds the technical structure: data generator, database, application, AI layer and agent |
| Writes the planning calculations he has learned, with his own tests (examples below) | Writes the parts above the learner's current level, to a professional standard |
| Reviews every piece Claude writes and approves it before it is merged | Explains every piece in plain words before asking for approval |
| Checks results against Excel and his own experience | Keeps the code consistent, tested and documented |

**The interview rule.** A recruiter or interviewer may point at any part of the project and ask "how does this
work and why did you build it this way?" Before a piece counts as done, the learner can answer that in his own
words: what it does, why it is designed that way, and what would break without it. He does not need to be able to
type it from memory. This is the only condition on Claude-written code.

**Attribution.** No "written by Claude" labels on files. Commits already carry a `Co-Authored-By` line, and the
README states that the project was built with Claude Code as pair programmer. Recruiters increasingly ask how
candidates use AI tools; showing a controlled, reviewed AI-assisted workflow is a strength, and hiding it would be a
risk if asked in an interview.

**What the learner writes himself, as gates pass**

| After gate | The learner adds to StockPilot |
|---|---|
| Y5 + Y7 | `stock_value()` and the total stock value report |
| Y9 + P4 | A reorder report for BR03 from the sample CSV |
| P3 + Y11 | `safety_stock()` with tests that match the Excel results within 0.01 |
| S6 + P7 | ABC classification in SQL, checked against Excel |

Existing code (`src/data/generate_master_data.py`, `scripts/load_stock_to_sqlite.py`, `scripts/profile_stock.py`,
`src/utils/stock_status.py` and their tests) stays as part of the project. The learner walks through each file with
Claude under the interview rule during the StockPilot build block.

## 7a. What makes StockPilot different

Proposals for the learner to confirm. Most inventory portfolio projects are a dashboard on a Kaggle dataset. These
features come from real operational problems and are rare in junior portfolios:

1. **Stock accuracy that cannot hide behind the net figure.** Based on the learner's own experience of counts judged
   by total value within a tolerance, where hundreds of item-level variances cancelled out to a small net figure.
   StockPilot reports line-level and gross accuracy next to the net figure and shows how netting hides problems.
   Employer names are never used.
2. **A planning engine an analyst can audit.** Safety stock, reorder points, EOQ and ABC/XYZ, each traceable to a
   business rule, a book formula and a hand check in Excel.
3. **An AI analyst that cannot invent numbers.** Every number in an AI answer carries an evidence record and a claim
   checker rejects unsupported numbers (existing rule, PROJECT_ARCHITECTURE.md section 7).
4. **An agent with a human in control.** Six approved tools, limits, approval workflow and an audit log; it proposes,
   a planner approves.
5. **A realistic synthetic retailer.** Multi-branch, 16 categories and 110 subcategories, suppliers with lead times,
   procurement documents, seasonal and intermittent demand.
**Phase 2 backlog, not committed (D-040).** Ideas only; one enters the build only with available data, a clear
business value, a passed prerequisite gate and an acceptance test.

6. **SKU segmentation by cluster analysis** (MSc Data Science 5.2). Groups items by several demand features. It
   answers a different question from ABC-XYZ and is not more accurate; it comes after the learner has built ABC-XYZ.
7. **Category portfolio view** (MSc Strategic Management 5.4, 5.5). A real BCG matrix needs market growth and
   relative market share, which the synthetic data does not have; a growth and margin view is possible but must not
   be called BCG.
8. **Product life cycle awareness** (MSc Strategic Management 4.3). Different forecast and excess rules for new,
   mature and phase-out items.
9. **Decision support positioning** (MSc Data Utilization Unit 7). Used in the README once the system makes a
   real recommendation.

The learner may add pain points from his own work; each one becomes a candidate feature.

## 8. Progress records

| Record | File | What it holds |
|---|---|---|
| Learning | LEARNING_LOG.md | Each task with Independent, With hints or Full solution; recall results |
| Skill gates | SKILLS_MATRIX.md | Gate status: not started, in progress, passed (date) |
| Project | PROGRESS_TRACKER.md | Code, tests and deliverables; next exact task |
| Decisions | DECISIONS_LOG.md | Every plan change, with reason and approval |

Project status and learning status are reported separately. Green tests are not evidence of learning.

## 9. Estimated duration

Estimate only, to be corrected after the first two weeks based on the real pace.

At 6 hours per study day. Skill gates depend partly on recall across days (rule R5), so more hours per day do not
shorten the foundation stage in full proportion.

| Stage | Gates | Estimated study days |
|---|---|---|
| Foundation | P1 to P11, S1 to S7, Y1 to Y12 (run in parallel) | 25 to 32 |
| Planning engine and forecasting in Python | Later stages 1 and 2 | 15 to 19 |
| Power BI | Later stage 3 | 6 to 8 |
| Application, AI and agent | Later stage 4 | 18 to 22 |
| Portfolio | Later stage 5 | 5 |
| **Total** | | **about 70 to 85 study days** (about 80 to 100 calendar days with rest days), against 72 remaining in the old plan |

Gates P12 to P33 (profit measures, business terms, procurement and the D-032 to D-034 topics) run in the planning
block during the later stages, so they are inside these estimates, not added on top.

The joint StockPilot build block (60 minutes daily) runs from the first session, so project work does not wait for
the foundation stage to finish.

Rest days stay at one in seven. Certificates that are already earned stay recorded. Certificate windows move with
the gates and are no longer part of the daily block.

## 10. Content corrections

Confirmed errors in [docs/lessons/day-03.md](lessons/day-03.md), to be fixed after approval:

1. Kitchen and Home were described as having "about 45 days of cover". The table shows **days of inventory**, a
   value and COGS measure. Days of cover uses units and daily demand.
2. "Move stock between categories" is not supported by the data. There is no availability, service target or lead
   time by category. Correct wording: review inventory investment by category after checking these.
3. "About 91 percent" demand-weighted availability cannot be calculated from the numbers given. It must be labelled
   as an assumed figure or calculated from complete data.
4. "Order fill is always lower than line fill" is wrong as a rule. It is usually lower for multi-line orders, and
   0.92 to the power of 10 assumes that lines fail independently.

Also corrected in this session: on Day 6 Claude wrongly said SQLite rejects an alias in `WHERE`.

## 11. Files that change after approval

| File | Change |
|---|---|
| DECISIONS_LOG.md | D-038: this redesign, superseding D-028 and the day-by-day schedule |
| CLAUDE.md | Teaching rules R1 to R12; remove "never ask the learner to write Python" |
| DAILY_LESSON_TEMPLATE.md | Session format (section 5) and learning cycle (section 4) |
| MASTER_PROGRAMME.md | Stages and gates instead of dated phases; estimate instead of fixed end date |
| DAILY_STUDY_PLAN.md | Replaced by the gate plan. The old day plan is kept in Git history |
| SKILLS_MATRIX.md | Diagnostic results; gate status columns |
| PROGRESS_TRACKER.md | New position: Foundation stage, first gates P1, S1, Y1 |
| LEARNING_LOG.md | Mastery record format |
| docs/lessons/day-03.md | The four corrections in section 10 |
| README.md | One line: built with Claude Code as pair programmer; the differentiators in section 7a once confirmed |
| MASTER_PROGRAMME.md, section 1 | 6 hours per study day |

Rollback: every change is one Git commit, so the old plan can be restored with `git revert`.

## 12. First session under the new plan

| Block | Content |
|---|---|
| Recall | Two SQL questions from the diagnostic, without notes |
| P1 | Average daily demand and standard deviation (Chopra 12.2), in Excel on the sample data |
| S1 | `COUNT` and `AVG` with `GROUP BY`; finish the diagnostic question on non-moving items |
| Y1 | Variables, arithmetic and `print`: stock value of one item, written by the learner |
| Independent task | Excel and SQL: average demand per category, two ways, same answer |
| StockPilot build | Confirm the differentiators in section 7a; walk through the master data generator under the interview rule |
