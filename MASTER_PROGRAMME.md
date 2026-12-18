# Master programme

StockPilot AI: Supply Chain, Data Analytics and AI Development Programme. First approved 22 November 2026 as a
90-day programme; redesigned on 18 December 2026 as a mastery-based programme (D-038). How the programme runs:
[docs/PROGRAMME_REDESIGN.md](docs/PROGRAMME_REDESIGN.md). Gates and book chapters: [DAILY_STUDY_PLAN.md](DAILY_STUDY_PLAN.md).

Related files: [README](README.md) · [Master programme](MASTER_PROGRAMME.md) · [Daily plan](DAILY_STUDY_PLAN.md) · [Progress](PROGRESS_TRACKER.md)

## 1. Facts

| Item | Value |
|---|---|
| Start | Mon 23 Nov 2026 (Day 1) |
| Days 1 to 6 | Done under the original day-by-day plan (23 Nov to 18 Dec 2026) |
| From Day 8 | Skill gates (D-038). A gate passes on a new problem solved independently, explained, and recalled at the next session |
| End | Set by mastery. Estimate on 18 Dec 2026: about 70 to 85 more study days, revised after two weeks |
| Rhythm | Six study days, then one rest day |
| Hours per study day | 6 (was 4.5) |
| Budget | 0 EUR required, 50 EUR maximum |
| Operating system | Windows 11 |
| Outside the study hours | 45 minutes daily for German and job applications |

## 2. Daily time allocation (360 minutes)

| Block | Minutes | Content |
|---|---|---|
| Recall check | 15 | Earlier skills, no notes |
| Inventory planning and Excel | 100 | One planning concept from the book, calculated by the learner in Excel |
| SQL | 50 | One SQL skill on stock data |
| Python | 90 | One Python skill, written by the learner |
| Independent task | 30 | One new problem combining today's skills |
| StockPilot build | 60 | Joint build under the interview rule |
| Log and Git | 15 | Task levels, gate status, tests, commit |
| **Total** | **360** | 6 hours, plus a 10-minute break after each block |

## 3. Career outcome

Supply chain plus data analytics plus applied AI. Priority titles: Inventory Analyst, Supply Chain Analyst,
Operations Analyst. Also: Inventory Controller, Inventory Specialist, Replenishment Analyst, Supply Chain Reporting
Analyst, Inventory Planning Analyst, Junior Demand Planner, Supply Chain Systems Analyst.
Detail: [CAREER_ROADMAP.md](CAREER_ROADMAP.md).

The programme adds analytical and AI evidence to 11+ years of operational inventory experience. It does not
qualify anyone for senior planning or AI engineering roles on its own.

## 4. Phases

The phase goals, deliverables and assessment criteria below are kept. Their day numbers and dates are from the
original plan and no longer apply: since D-038 each phase starts when its gates pass. The mapping from phases to
stages and gates is in [DAILY_STUDY_PLAN.md](DAILY_STUDY_PLAN.md), "Later stages". Deliverable due days below are
the original targets, kept for reference only.

### Phase 1. Foundations (Days 1 to 14)

**Learning objective:** Python fundamentals, VS Code and terminal, Git and GitHub, CSV and JSON, SQL fundamentals, inventory terms and KPIs.

**Technical skills:** Python basics, files, exceptions, first pandas, SQLite, pytest, Git.

**Supply chain topics:** SCOR overview, inventory terms, master data, demand patterns, inventory flow, cycle counts.

**Deliverables:**

- DEL-01 Repository and workspace pushed to GitHub (Day 1)
- DEL-02 Data dictionary reviewed, questions logged (Day 6)
- DEL-03 Baseline skills assessment recorded (Day 6)
- DEL-04 Validation and cleaning scripts for the v1 files (Day 12)
- DEL-05 Synthetic data generator v1 (six files) with tests (Day 13)

**Assessment criteria:** At least 10 commits pushed. Generator v1 writes six files. Same seed gives identical files. At least 8 validation checks pass. You explain each file in the repository.

### Phase 2. Data analytics (Days 15 to 28)

**Learning objective:** Analyse inventory data and communicate findings.

**Technical skills:** pandas groupby and merge, SQL joins, CASE, CTEs, window functions, Excel Power Query, Power BI model, DAX.

**Supply chain topics:** Inventory KPI definitions, availability, accuracy, supplier delivery, procure to pay, KPI design.

**Deliverables:**

- DEL-06 Synthetic data generator v2 (five more files) (Day 19)
- DEL-07 Data-quality checks (8 or more) and report (Day 20)
- DEL-08 SQL query set (15 or more queries, cross-checked) (Day 25)
- DEL-09 Power BI dashboard v1 (8 or more KPIs) (Day 27)
- DEL-10 Branch performance report (Day 27)

**Assessment criteria:** 15 or more saved SQL queries checked against pandas. Data-quality report with 8 or more checks. Dashboard with 8 or more KPIs. Model diagram.

### Phase 3. Inventory planning engine (Days 29 to 42)

**Learning objective:** Produce reliable inventory calculations without AI.

**Technical skills:** Cumulative sums, standard deviation, NormalDist, pytest parametrize and approx, integration tests.

**Supply chain topics:** ABC, XYZ, demand variability, lead-time demand, safety stock, service levels, reorder point, EOQ, excess and obsolete stock.

**Deliverables:**

- DEL-11 ABC and XYZ module with tests (Day 31)
- DEL-12 Planning engine: safety stock, reorder point, EOQ, proposals (Day 40)
- DEL-13 Stockout and excess detection (Day 41)
- DEL-14 Calculation test suite (30 or more tests, 5 hand checks) (Day 41)

**Assessment criteria:** Every formula in BUSINESS_RULES.md implemented. 30 or more tests pass. 5 hand checks recorded within 0.01. Proposals produced with no AI.

### Phase 4. Forecasting and supply-chain performance (Days 43 to 56)

**Learning objective:** Identify supply-chain problems and explain their operational impact.

**Technical skills:** Time series in pandas, rolling windows, chronological split, Plotly, report generation.

**Supply chain topics:** Forecasting methods, MAE, WAPE, bias, business impact of error, supplier lead times, procurement TCO and supplier scorecards, root cause, exceptions.

**Deliverables:**

- DEL-15 Forecast module (naive, moving average, smoothing, metrics) with tests (Day 48)
- DEL-16 Forecast comparison report (Day 50)
- DEL-17 Supplier performance analysis (Day 52)
- DEL-18 Inventory exception report (Day 55)
- DEL-19 Project 3 case study draft (final version Day 88) (Day 55)

**Assessment criteria:** Chronological split. Naive baseline plus at least two methods. MAE, WAPE, bias reported. Supplier report. Exception report. Project 3 draft.

### Phase 5. StockPilot application and LLM integration (Days 57 to 70)

**Learning objective:** Run a working inventory application with an AI assistant.

**Technical skills:** Streamlit, app structure, SQLite access layer, logging, APIs, environment variables, Pydantic, structured outputs, prompts.

**Supply chain topics:** ERP and MRP basics, planning reviews, returns and reverse logistics, briefings, evidence-based reporting.

**Deliverables:**

- DEL-20 App skeleton, CSV upload and dashboard page (Day 60)
- DEL-21 Forecasting and planning pages (Day 61)
- DEL-22 AI provider layer: mock provider and optional Claude provider (Day 67)
- DEL-23 AI briefing with evidence records and claim checker (Day 69)

**Assessment criteria:** App starts from a clean clone with one command. Mock mode needs no key. 10 briefings with zero unsupported numbers. API errors handled.

### Phase 6. AI agent and professional controls (Days 71 to 84)

**Learning objective:** Investigate problems with a controlled agent, with a person approving every action.

**Technical skills:** Tool calling, JSON schemas, agent loop, limits, approval state, audit log, evaluation, prompt injection.

**Supply chain topics:** Replenishment controls, transport modes and freight, Incoterms 2020, customs documents and landed cost, approval in purchasing, audit trails, risk and resilience.

**Deliverables:**

- DEL-24 Six agent tools with Pydantic models and tests (Day 75)
- DEL-25 Agent controller with limits (Day 76)
- DEL-26 Approval workflow and audit log (Day 79)
- DEL-27 Security tests: prompt injection and secrets (Day 81)
- DEL-28 Evaluation set (40 cases) run and results recorded (Day 83)

**Assessment criteria:** Six tools validated. 40 evaluation cases run. Tool choice correct in 90 percent or more. Zero unsupported numbers. 5 or more injection tests pass. Every decision audited.

### Phase 7. Portfolio and career preparation (Days 85 to 90)

**Learning objective:** Make the work ready to show employers.

**Technical skills:** Architecture diagrams, documentation checks, screen recording.

**Supply chain topics:** Explaining SCOR, KPIs and results to managers; interview preparation.

**Deliverables:**

- DEL-29 Final README, architecture diagram and documentation (Day 86)
- DEL-30 Test and evaluation report (Day 87)
- DEL-31 Power BI documentation and screenshots; Project 3 final (Day 88)
- DEL-32 Demo video (3 to 5 minutes) (Day 89)
- DEL-33 CV text, LinkedIn text, interview presentation (Day 90)
- DEL-34 Personal portfolio website on GitHub Pages (Day 90, D-031)

**Assessment criteria:** README, diagram, data dictionary, formulas, test and evaluation report, screenshots, 3 to 5 minute video, CV and LinkedIn text, 10-minute presentation.


## 5. Three projects

| Project | Description | Main folders |
|---|---|---|
| 1. StockPilot AI | Multi-branch inventory intelligence and replenishment app with an AI analyst, six-tool agent and approval workflow | `src/`, `app/`, `tests/`, `evals/` |
| 2. Supply Chain Performance Dashboard | Power BI report on the same synthetic company | `dashboard/` |
| 3. Demand Forecasting Case Study | Python study comparing naive, moving average and exponential smoothing with a chronological split | `notebooks/` |

## 6. Rules

1. All data is synthetic. Label all results as simulated.
2. Python calculates every number. The LLM never calculates or invents numbers.
3. Every numerical claim in an AI answer carries an evidence record (source tool, business rule, returned result, dataset and record).
4. No automatic purchase orders. No supplier contact. A person approves every proposal.
5. The mock AI provider works without an API key at all times.
6. One gate at a time per track. A gate passes only on a new problem solved independently, explained and recalled (D-038).
7. No silent changes. Changes go through [DECISIONS_LOG.md](DECISIONS_LOG.md).
8. If the estimate slips badly, cut optional features in the order in [RISKS_AND_RECOVERY.md](RISKS_AND_RECOVERY.md). Never cut testing, documentation or the gate rule.
9. StockPilot is a joint build: the learner owns the business logic and the planning calculations; Claude builds the technical structure; every part must pass the interview rule (D-038).

## 7. Technology stack

| Purpose | Tool |
|---|---|
| Programming | Python, pandas, NumPy |
| Database | SQLite, SQL |
| Application | Streamlit |
| Charts | Plotly |
| Business intelligence | Power BI Desktop |
| Validation | Pydantic |
| Testing | pytest |
| AI | Mock provider (default), Claude API provider (optional) |
| Development | VS Code, PowerShell, Git, GitHub, Claude Code |

## 8. Budget

| Item | Cost |
|---|---|
| Courses and documentation | 0 EUR |
| Python, VS Code, Git, GitHub, SQLite, Streamlit, Plotly, pytest, Pydantic, Power BI Desktop | 0 EUR |
| Claude Code | Included in the existing Claude Pro plan (D-021). Pro usage limits apply |
| Claude API calls | Not used (D-022). Mock provider only |
| Certificates | 0 EUR. Paid certificates postponed |

A Claude subscription and API usage are billed separately. The programme runs at 0 EUR extra: Claude Code on Pro, the app in mock mode.

## 9. Evidence status

The fixed evidence table for 15 January 2027 (Day 54) no longer applies after D-038. Deliverable status is kept in
[PROGRESS_TRACKER.md](PROGRESS_TRACKER.md); what can be shown to employers is whatever has passed its gates and the
interview rule at that date.

## 10. Weekly assessment

Each week, on the last study day: a 20-minute quiz on the week without notes, gate status review, the backlog of
plan ideas, and a PROGRESS_TRACKER.md review. Each phase ends with the acceptance criteria above.
