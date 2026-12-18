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
| MSc DS | IU MSc course book, *Data Science* |
| MSc DU | IU MSc course book, *Data Utilization* |
| MSc ASF | IU MSc course book, *Analytical Software and Frameworks* |
| MSc ASC | IU MSc course book, *Application Scenarios and Case Studies* |
| MSc MGE | IU MSc course book, *Managing in a Global Economy* |
| MSc SM | IU MSc course book, *Strategic Management* |
| MSc ARM | IU MSc course book, *Advanced Research Methods* |
| SAP | SAP S/4HANA course material: Materials Management (MM) and Sales and Distribution (SD) modules |
| LSS | AIGPE Lean Six Sigma White Belt course material |
| Excel course | *Excel Advanced Course: Inventory and Logistics Focus* and its practice workbook (exercise bank for Excel skills) |
| Power BI course | *Power BI for Business Intelligence* with the AdventureWorks files |
| Google DA | Google course material: *Process Data from Dirty to Clean*; *The Power of Statistics* |

Not used: the MSc thesis (virtual reality in marketing) and the seminar on managing people, which are outside this
programme's scope.

Where none of these books covers a topic, the plan says so and the lesson uses a standard method, stated as such.

## Phase 1 (MVP) and Phase 2 (backlog)

Decided 18 Dec 2026 (D-040).

- **Phase 1, MVP, job-ready core:** gates P1 to P11, the SQL track S1 to S7, the Python track Y1 to Y12, and a
  working, tested StockPilot slice (stock value, days of cover, ABC-XYZ, safety stock, reorder point, forecast with
  accuracy). Every Phase 1 gate uses the same problem across Excel, SQL and Python where possible.
- **Phase 2, backlog, deferred:** gates P12 to P33 and every course add-on not listed for a Phase 1 gate. Phase 2
  items never block Phase 1 progress and start only after the Phase 1 slice works.

## Track P: Inventory planning with Excel (priority track)

| Gate | Skill | Learner task (new problem) | Source |
|---|---|---|---|
| P1 | Average demand, lead time and their variation | Daily sales and supplier lead times of 3 items: `AVERAGE` and `STDEV.S`; which item is riskier and why | Chopra 12.2; MSc DS 1.4; Google DA (*The Power of Statistics*, week 1) |
| P2 | Service level: cycle service level and fill rate | Explain both for one item; fill rate from given shortages | Chopra 13.1; Vandeput IO 4.1, 7.1 |
| P3 | Safety stock | Safety stock for 5 items at 90, 95 and 99 percent with `NORM.S.INV` | Chopra 12.3, Appendix 12B; Vandeput IO 4.2 to 4.3 |
| P4 | Reorder point and lead time | Reorder point for 5 items; flag which need an order today | MSc OIM 5.2; Chopra 12.3; Vandeput IO ch. 3 |
| P5 | Inventory policies | Continuous or periodic review for 3 situations, with reasons | Vandeput IO ch. 1 and 5 |
| P6 | Order quantity: EOQ, MOQ, pack size and cycle inventory | Order quantity for 3 items with a minimum order quantity and pack multiple; effect of doubling the order cost | Chopra 11.3, Appendix 11A; MSc OIM 5.1; Vandeput IO ch. 2 |
| P7 | ABC, XYZ and the ABC-XYZ matrix; intermittent demand | Classify 20 items by value and by demand variability; name the policy for each cell | No full chapter in the books; standard method. Cluster analysis (MSc DS 5.2) is a Phase 2 extension that answers a different question, not a replacement |
| P8 | Simple forecasts: naive and moving average | Forecast 4 items | Vandeput DSF ch. 1; Chopra 7.5; MSc OIM 2.3; MSc DS 5.4 |
| P9 | Forecast error: bias, MAE, MAPE, RMSE | Compare two forecasts and choose one, with reasons | Vandeput DSF ch. 2; Chopra 7.6; MSc OIM 2.4; MSc DS 2.2 |
| P10 | Exponential smoothing | Simple and trend smoothing; choose alpha | Vandeput DSF ch. 3 and 5; Chopra 7.5, 7.7 |
| P11 | Inventory KPIs, corrected | Turnover, days of inventory versus days of cover, availability, fill rates, accuracy from raw data | Chopra ch. 3 and 13; corrected Day 3 notes |
| **Phase 2 backlog starts here** | | | |
| P12 | Retail profit measures: gross and net margin, markup, break-even, GMROI, sell-through | Margin, GMROI (BR-19) and sell-through (BR-20) for 3 categories; break-even units for one item | Personal MBA: Profit Margin, Breakeven; BUSINESS_RULES.md BR-19, BR-20 |
| P13 | Business and investor terms (explain, not built): valuation, equity, pre- and post-money, royalty deal, burn rate, runway, CAC, LTV, EBITDA, run rate | Read one pitch case and explain each term in numbers | Personal MBA: Lifetime Value, Allowable Acquisition Cost, Cash Flow Cycle; standard definitions for the rest |
| P14 | Procure to pay: purchase order, goods receipt, invoice, three-way match, purchase price variance | Run a three-way match on 5 synthetic invoices and explain each mismatch | SAP MM module (purchase requisition, purchase order, goods receipt, invoice receipt); D-037 data |
| P15 | Supplier performance: supplier fill rate, on time in full, lead-time variability | Scorecard numbers for 5 suppliers (BR-18); effect of lead-time variation on safety stock | Chopra 12.4; Vandeput IO ch. 6 |
| P16 | Quantity discounts and price breaks | Decide whether to take a volume discount for one item | Chopra 11.5 |
| P17 | Sourcing: total cost of ownership, scorecards, Kraljic, primary and backup suppliers, 3PL, negotiation basics | TCO and Kraljic position for 5 suppliers | Chopra ch. 15; MSc MGE 8.2; MSc SM 5.3 (outsourcing) |
| P18 | Transportation, freight, Incoterms, customs, landed cost | Landed cost of one import order | Chopra ch. 14; MSc MGE 8.3; Incoterms: no chapter in the books |
| P19 | Supply chain drivers, metrics and SCOR | Map StockPilot's company to the SCOR processes and Chopra's drivers | Chopra ch. 1 and 3; MSc MGE 8.1; MSc SM 2.3 (five forces); SCOR: no chapter in the books |
| P20 | Supply chain finance: cash-to-cash, working capital | Cash-to-cash cycle for the synthetic company | Chopra ch. 3; Personal MBA: Cash Flow Cycle |
| P21 | Distribution network design, omnichannel, cross-docking, centre of gravity | Centre of gravity for a new warehouse | Chopra ch. 4 and 5; MSc OIM Unit 3 |
| P22 | Warehouse operations and KPIs; WMS, TMS, RFID | KPI set for the synthetic warehouse | No chapter in the books; standard method |
| P23 | DRP and multi-echelon inventory | Warehouse-to-store replenishment for 3 items | Chopra 11.7, 12.8 |
| P24 | Aggregate planning and S&OP | One S&OP month for one category | Chopra ch. 8 and 9 |
| P25 | Bullwhip effect | Simulate order amplification over 4 tiers | Chopra ch. 10 |
| P26 | Returns and reverse logistics; sustainability trade-offs | Returns flow for one category | Chopra ch. 17 |
| P27 | Optimisation with linear programming and Excel Solver | Warehouse-to-store transport problem | Chopra 8.5, 8.6; MSc OIM 3.3 |
| P28 | Lean, Six Sigma, Theory of Constraints | Find the constraint in a receiving process | Goldratt; MSc OIM Unit 4; LSS (DMAIC, seven basic quality tools, Lean) |
| P29 | ERP and MRP basics | MRP table for one item | MSc OIM 5.3; SAP MM and SD modules |
| P30 | Planner decision biases when approving AI proposals | Review 5 proposals for anchoring and automation bias | MSc OIM Unit 7 |
| P31 | Project management: scope, Gantt, critical path, Agile and Scrum | Plan for the next StockPilot stage | MSc ASC Unit 1 (Scrum, Kanban, tracking progress) |
| P32 | Product life cycle: new, growth, mature, phase-out; effect on forecasts and excess stock | Assign a life-cycle stage to 10 items and say how each changes the forecast and the reorder decision | MSc SM 4.3; DATA_DICTIONARY.md product status |
| P33 | Category portfolio analysis: BCG and GE-McKinsey matrices | Place the 16 categories on a growth and margin matrix and recommend where to put inventory investment | MSc SM 5.4, 5.5 |

Excel skills taught inside these gates when needed: `SUMIF`, `SUMIFS`, `COUNTIF`, `AVERAGEIF`, absolute references,
`IF`, `XLOOKUP`, `INDEX`/`MATCH`, `IFERROR`, data validation, conditional formatting, pivot tables, `NORM.S.INV`,
charts, Solver. Extra practice: the Excel course lessons 1 to 7.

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

Source: Kaggle Intro to SQL and Advanced SQL (free), SQLite documentation. Background on databases (relational
versus NoSQL, row versus column storage, data warehousing): MSc ASF 1.4, 2.4, Unit 7.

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
| Y12 | pandas basics | Repeat Y9 with pandas; compare results | McKinney ch. 5 and 6.1; MSc ASF 3.2 |

Optional Arabic reference: *البرمجة بلغة بايثون* in the Digital Books folder (contents not yet checked).

## Later stages

Each stage starts when its required gates have passed. Deliverable IDs are listed in
[MASTER_PROGRAMME.md](MASTER_PROGRAMME.md) section 4.

| Stage | Requires | Content | Deliverables |
|---|---|---|---|
| A. Data foundation | Runs from the first session in the StockPilot build block | Generator v1 and v2, validation and data-quality checks, walked through under the interview rule. Sources: MSc DS 3.2; MSc ASC Unit 3; MSc ARM 4.4 (missing data); Google DA (*Process Data from Dirty to Clean*) | DEL-04 to DEL-07 |
| B. Analytics | S1 to S6, P11 | SQL query set, Power BI dashboard, branch report. Sources: Power BI course; MSc DS 3.3 (visualisation) | DEL-08 to DEL-10 |
| C. Planning engine | P1 to P7, Y1 to Y11 | ABC/XYZ, safety stock, reorder point, EOQ, stockout and excess detection, test suite; the learner writes the calculations | DEL-11 to DEL-14 |
| D. Forecasting and performance | P8 to P10, Y12 | Forecast module, comparison report, supplier analysis, exception report, Project 3. Phase 2 extensions: SKU segmentation by cluster analysis; regression to describe how sales move with promotions and season (association, not proof of cause). Sources: MSc DS 5.2, 5.3, 5.4; MSc ARM Unit 2 (case study design) for Project 3 | DEL-15 to DEL-19 |
| E. Application and AI | Stages C and D | App, planning pages, mock AI provider, evidence-based briefing. Sources: MSc DU Unit 7 (decision support), Unit 3 (natural language processing); Anthropic AI Fluency material | DEL-20 to DEL-23 |
| F. Agent and controls | Stage E | Six tools, controller, approval and audit log, security tests, 40-case evaluation. Sources: MSc DU Unit 8 (data security and protection); MSc ARM Unit 6 (evaluation research) | DEL-24 to DEL-28 |
| G. Portfolio and career | Stage F | README, diagrams, reports, demo video, CV and LinkedIn text, portfolio website | DEL-29 to DEL-34 |

## Certificates

| Certificate | Link | Taken during | Status |
|---|---|---|---|
| Kaggle: Python | https://www.kaggle.com/learn/python | Done | Earned 16 Dec 2026 |
| Kaggle: Intro to SQL | https://www.kaggle.com/learn/intro-to-sql | Gates S1 to S4 | Not started |
| Kaggle: Pandas | https://www.kaggle.com/learn/pandas | Gate Y12 | Not started |
| Microsoft Learn: Power BI learning paths | https://learn.microsoft.com/en-us/training/paths/prepare-data-power-bi | Stage B | Not started |
| Anthropic Academy: AI Fluency | https://www.anthropic.com/learn | Before the redesign | Confirmed by the learner, 18 Dec 2026 |
| Anthropic Academy: Building with the Claude API | https://anthropic.skilljar.com/claude-with-the-anthropic-api/287803 | Stages E and F | Not started. Skip steps that need a paid API key (D-022) |
| AIGPE Lean Six Sigma White Belt | (course completed outside the programme) | Before the programme | Confirmed by the learner, 18 Dec 2026 |
| Optional: Microsoft PL-300 | https://learn.microsoft.com/en-gb/certifications/exams/pl-300 | After stage B | Paid exam, above the 50 EUR budget |

Certificate names use **Ahmed Motwaly**, the same name as the CV and passport.
