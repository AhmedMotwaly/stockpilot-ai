# Study plan: skill gates

From Day 8 the programme runs by skill gates, not by a fixed day-by-day calendar (D-038). Rules, session format and
the learning cycle are in [docs/PROGRAMME_REDESIGN.md](docs/PROGRAMME_REDESIGN.md). Actual progress goes in
[PROGRESS_TRACKER.md](PROGRESS_TRACKER.md) and [LEARNING_LOG.md](LEARNING_LOG.md).

The day-by-day plan used for Days 1 to 6 is kept in Git history (commit f8a5bd3 and earlier).

**Study time:** 6 hours on every study day, six study days then one rest day. German and job applications:
45 minutes daily, outside this plan.

**Gate rule:** a gate passes when the learner solves a new problem (not the taught example) independently, explains
it, and passes the recall check at the next session. Gates in different tracks run in parallel. Within a track,
gates run in order.

**Book references** (all in the learner's `Desktop\02 Learning` folder):

| Short name | Book or course |
|---|---|
| Chopra | Chopra, Meindl and Kalra, *Supply Chain Management: Strategy, Planning, and Operation* (2016) |
| Vandeput IO | Vandeput, *Inventory Optimization: Models and Simulations* |
| Vandeput DSF | Vandeput, *Data Science for Supply Chain Forecasting*, 2nd ed. (extract: chapters 1 to 10) |
| MSc OIM | IU MSc course book, *Operations and Information Management* |
| McKinney | McKinney, *Python for Data Analysis* |
| Goldratt | Goldratt, *The Goal* |
| Personal MBA | Kaufman, *The Personal MBA* |

Where none of these books covers a topic, the plan says so and the lesson uses a standard method, stated as such.

## Track P: Inventory planning with Excel (priority track)

| Gate | Skill | Learner task (new problem) | Source |
|---|---|---|---|
| P1 | Average demand and its variation | Daily sales of 3 items: `AVERAGE` and `STDEV.S`; which item is more variable and why it matters | Chopra 12.2 |
| P2 | Service level: cycle service level and fill rate | Explain both for one item; fill rate from given shortages | Chopra 13.1; Vandeput IO 4.1, 7.1 |
| P3 | Safety stock | Safety stock for 5 items at 90, 95 and 99 percent with `NORM.S.INV` | Chopra 12.3, Appendix 12B; Vandeput IO 4.2 to 4.3 |
| P4 | Reorder point and lead time | Reorder point for 5 items; flag which need an order today | MSc OIM 5.2; Chopra 12.3; Vandeput IO ch. 3 |
| P5 | Inventory policies | Continuous or periodic review for 3 situations, with reasons | Vandeput IO ch. 1 and 5 |
| P6 | Order quantity: EOQ and cycle inventory | EOQ for 3 items; effect of doubling the order cost | Chopra 11.3, Appendix 11A; MSc OIM 5.1; Vandeput IO ch. 2 |
| P7 | ABC and XYZ classification | Classify 20 items with cumulative percentage | No full chapter in the books; standard method |
| P8 | Simple forecasts: naive and moving average | Forecast 4 items | Vandeput DSF ch. 1; Chopra 7.5; MSc OIM 2.3 |
| P9 | Forecast error: bias, MAE, MAPE, RMSE | Compare two forecasts and choose one, with reasons | Vandeput DSF ch. 2; Chopra 7.6; MSc OIM 2.4 |
| P10 | Exponential smoothing | Simple and trend smoothing; choose alpha | Vandeput DSF ch. 3 and 5; Chopra 7.5, 7.7 |
| P11 | Inventory KPIs, corrected | Turnover, days of inventory versus days of cover, availability, fill rates, accuracy from raw data | Chopra ch. 3 and 13; corrected Day 3 notes |
| P12 | Retail profit measures: gross and net margin, markup, break-even, GMROI, sell-through | Margin, GMROI (BR-19) and sell-through (BR-20) for 3 categories; break-even units for one item | Personal MBA: Profit Margin, Breakeven; BUSINESS_RULES.md BR-19, BR-20 |
| P13 | Business and investor terms (explain, not built): valuation, equity, pre- and post-money, royalty deal, burn rate, runway, CAC, LTV, EBITDA, run rate | Read one pitch case and explain each term in numbers | Personal MBA: Lifetime Value, Allowable Acquisition Cost, Cash Flow Cycle; standard definitions for the rest |
| P14 | Procure to pay: purchase order, goods receipt, invoice, three-way match, purchase price variance | Run a three-way match on 5 synthetic invoices and explain each mismatch | No chapter in the books; standard method; D-037 data |
| P15 | Supplier performance: supplier fill rate, on time in full, lead-time variability | Scorecard numbers for 5 suppliers (BR-18); effect of lead-time variation on safety stock | Chopra 12.4; Vandeput IO ch. 6 |
| P16 | Quantity discounts and price breaks | Decide whether to take a volume discount for one item | Chopra 11.5 |
| P17 | Sourcing: total cost of ownership, scorecards, Kraljic, primary and backup suppliers, 3PL, negotiation basics | TCO and Kraljic position for 5 suppliers | Chopra ch. 15 |
| P18 | Transportation, freight, Incoterms, customs, landed cost | Landed cost of one import order | Chopra ch. 14; Incoterms: no chapter in the books |
| P19 | Supply chain drivers, metrics and SCOR | Map StockPilot's company to the SCOR processes and Chopra's drivers | Chopra ch. 1 and 3; SCOR: no chapter in the books |
| P20 | Supply chain finance: cash-to-cash, working capital | Cash-to-cash cycle for the synthetic company | Chopra ch. 3; Personal MBA: Cash Flow Cycle |
| P21 | Distribution network design, omnichannel, cross-docking, centre of gravity | Centre of gravity for a new warehouse | Chopra ch. 4 and 5; MSc OIM Unit 3 |
| P22 | Warehouse operations and KPIs; WMS, TMS, RFID | KPI set for the synthetic warehouse | No chapter in the books; standard method |
| P23 | DRP and multi-echelon inventory | Warehouse-to-store replenishment for 3 items | Chopra 11.7, 12.8 |
| P24 | Aggregate planning and S&OP | One S&OP month for one category | Chopra ch. 8 and 9 |
| P25 | Bullwhip effect | Simulate order amplification over 4 tiers | Chopra ch. 10 |
| P26 | Returns and reverse logistics; sustainability trade-offs | Returns flow for one category | Chopra ch. 17 |
| P27 | Optimisation with linear programming and Excel Solver | Warehouse-to-store transport problem | Chopra 8.5, 8.6; MSc OIM 3.3 |
| P28 | Lean, Six Sigma, Theory of Constraints | Find the constraint in a receiving process | Goldratt; MSc OIM Unit 4 |
| P29 | ERP and MRP basics | MRP table for one item | MSc OIM 5.3 |
| P30 | Planner decision biases when approving AI proposals | Review 5 proposals for anchoring and automation bias | MSc OIM Unit 7 |
| P31 | Project management: scope, Gantt, critical path, Agile and Scrum | Plan for the next StockPilot stage | MSc *Application Scenarios and Case Studies* (Agile) |

Excel skills taught inside these gates when needed: `SUMIF`, `SUMIFS`, `COUNTIF`, `AVERAGEIF`, absolute references,
`IF`, `XLOOKUP`, pivot tables, `NORM.S.INV`, charts, Solver.

## Track S: SQL

| Gate | Skill | Learner task |
|---|---|---|
| S1 | `COUNT`, `AVG`, `MIN`, `MAX` with and without `GROUP BY` | Five questions on stock_snapshot |
| S2 | `HAVING` versus `WHERE` | Categories above a value threshold |
| S3 | `CASE` | Label items OK, REORDER or STOCKOUT |
| S4 | `JOIN`, including the fan-out trap | Join stock with products and suppliers; detect a doubled total |
| S5 | Subqueries and CTEs | Items above their category average |
| S6 | Window functions | Rank items in each category; running total for ABC |
| S7 | Dates | Weekly sales, last 28 days |

Source: Kaggle Intro to SQL and Advanced SQL (free), SQLite documentation.

## Track Y: Python from zero

| Gate | Skill | Learner task (blank file) | Source |
|---|---|---|---|
| Y1 | Values, variables, arithmetic, `print` with variables | Stock value of one item | McKinney 2.3 |
| Y2 | Text versus numbers; `int()` and `float()` | Convert values read as text, then calculate | McKinney 2.3 |
| Y3 | Lists and index | Quantities of 5 items; first, last, total | McKinney 3.1 |
| Y4 | Dictionaries and keys | One item as a dictionary; read and change fields | McKinney 3.1 |
| Y5 | `for` loops and running totals | Total stock value of a list of items | McKinney 2.3 |
| Y6 | `if`, `elif`, `else` | OK, REORDER, STOCKOUT for each item | McKinney 2.3 |
| Y7 | Functions: parameters and `return` | `stock_value()` and `days_of_cover()` with zero-demand handling | McKinney 3.2 |
| Y8 | List of dictionaries as a table | The 18 Dec 2026 diagnostic task, from a blank file | McKinney 3.1 |
| Y9 | Reading a CSV with `csv.DictReader` | Stock report from the 20-row sample | McKinney 3.3 |
| Y10 | Errors and `try`/`except`; bad data | Report rows with empty or negative values | McKinney 3.3 |
| Y11 | Writing tests with pytest | Five tests for the learner's own functions | pytest documentation |
| Y12 | pandas basics | Repeat Y9 with pandas; compare results | McKinney ch. 5 and 6.1 |

Optional Arabic reference: *البرمجة بلغة بايثون* in the Digital Books folder (contents not yet checked).

## Later stages

Each stage starts when its required gates have passed. Deliverable IDs are listed in
[MASTER_PROGRAMME.md](MASTER_PROGRAMME.md) section 4.

| Stage | Requires | Content | Deliverables |
|---|---|---|---|
| A. Data foundation | Runs from the first session in the StockPilot build block | Generator v1 and v2, validation and data-quality checks, walked through under the interview rule | DEL-04 to DEL-07 |
| B. Analytics | S1 to S6, P11 | SQL query set, Power BI dashboard, branch report | DEL-08 to DEL-10 |
| C. Planning engine | P1 to P7, Y1 to Y11 | ABC/XYZ, safety stock, reorder point, EOQ, stockout and excess detection, test suite; the learner writes the calculations | DEL-11 to DEL-14 |
| D. Forecasting and performance | P8 to P10, Y12 | Forecast module, comparison report, supplier analysis, exception report, Project 3 | DEL-15 to DEL-19 |
| E. Application and AI | Stages C and D | App, planning pages, mock AI provider, evidence-based briefing | DEL-20 to DEL-23 |
| F. Agent and controls | Stage E | Six tools, controller, approval and audit log, security tests, 40-case evaluation | DEL-24 to DEL-28 |
| G. Portfolio and career | Stage F | README, diagrams, reports, demo video, CV and LinkedIn text, portfolio website | DEL-29 to DEL-34 |

## Certificates

| Certificate | Link | Taken during | Status |
|---|---|---|---|
| Kaggle: Python | https://www.kaggle.com/learn/python | Done | Earned 16 Dec 2026 |
| Kaggle: Intro to SQL | https://www.kaggle.com/learn/intro-to-sql | Gates S1 to S4 | Not started |
| Kaggle: Pandas | https://www.kaggle.com/learn/pandas | Gate Y12 | Not started |
| Microsoft Learn: Power BI learning paths | https://learn.microsoft.com/en-us/training/paths/prepare-data-power-bi | Stage B | Not started |
| Anthropic Academy: AI Fluency | https://www.anthropic.com/learn | Stage E | Not started |
| Anthropic Academy: Building with the Claude API | https://anthropic.skilljar.com/claude-with-the-anthropic-api/287803 | Stages E and F | Not started. Skip steps that need a paid API key (D-022) |
| Optional: Microsoft PL-300 | https://learn.microsoft.com/en-gb/certifications/exams/pl-300 | After stage B | Paid exam, above the 50 EUR budget |

Certificate names use **Ahmed Motwaly**, the same name as the CV and passport.
