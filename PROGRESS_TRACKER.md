# Progress tracker

Record of actual progress. Since D-038 the programme runs by skill gates: rules in
[docs/PROGRAMME_REDESIGN.md](docs/PROGRAMME_REDESIGN.md), gates in [DAILY_STUDY_PLAN.md](DAILY_STUDY_PLAN.md),
task-level learning record in [LEARNING_LOG.md](LEARNING_LOG.md).
Claude Code updates this file at the end of every study session.

Status values: Not started, In progress, Done, Partial, Rest day. Gates: Not started, In progress, Passed (date).
Project status and learning status are recorded separately.

## Current position

| Item | Value |
|---|---|
| Today's programme day | Days 1 to 6 and Day 8 done (Day 8: 18 to 19 Dec 2026). Next study day: Day 9 |
| Current stage | Foundation: Track P (planning and Excel), Track S (SQL), Track Y (Python from zero), plus the StockPilot build block |
| Current gates | Phase 1 (MVP): P1, S1, Y1 (in progress, none passed). Planning documents frozen until these pass (D-040) |
| Next exact task | Day 9: recall check without notes (a new Y1 problem, a P1-style variation problem, a new WHERE question); P1 passes if the recall is independent; S1 gate on new problems (WHERE, GROUP BY, aggregates); Y1 gate retry on a new problem; start the course schedule: Kaggle Intro to SQL lessons 1 and 2, SAP End-to-End Unit 1 lesson 1, Hugging Face Agents Unit 1 first lesson |
| Study days completed | 7 |
| Estimate to finish | About 70 to 85 more study days at 6 hours (estimate of 18 Dec 2026; revise after two weeks) |
| Last commit | docs: complete day 6 with sql exercises, baseline skills and lesson notes (f8a5bd3) |
| Open errors | None in project code. The claude-mem plugin's background worker is unreachable and repeats a hook warning; unrelated to this project |

## Daily status

| Day | Date | Phase | Status | Commit | Notes |
|---|---|---|---|---|---|
| 1 | Mon 23 Nov 2026 | 1 | Done | 27d8a58 | Repo live; MIT licence; venv; gh installed |
| 2 | Tue 24 Nov 2026 | 1 | Done | 021a9ed + feat commit | stock_status 6/6 PASS; 10 problems done |
| 3 | Wed 25 Nov 2026 | 1 | Done (1 to 2 Dec 2026) | 7550430 | Stock value 9111.40 EUR matches hand check; teaching style changed mid-day |
| 4 | Thu 26 Nov 2026 | 1 | Done (3 to 5 Dec 2026) | see Day 4 log | Profiling script finds 4 of 4 planted problems; 7 tests pass |
| 5 | Fri 27 Nov 2026 | 1 | Done (7 to 12 Dec 2026) | see Day 5 log | Load script loads 20 of 20 rows; 8 queries give the expected row counts; 11 tests pass |
| 6 | Sat 28 Nov 2026 | 1 | Done (13 to 18 Dec 2026) | see Day 6 log | Supply chain, technical and build blocks done. Dictionary review gave 13 questions (Q-01 to Q-13), D-035 to D-037. Generator v1 writes 4 master files (5,000 SKUs) and passes all rules; 20 tests pass. SQL Q1 to Q5 and Excel pivot done; GROUP BY understood through the pivot; baseline quiz recorded (DEL-03) |
| 7 | Sun 29 Nov 2026 | Rest | Rest day | | 18 Dec 2026 used for the programme review, diagnostic and redesign (D-038); not counted as a study day |

From Day 8, study days are numbered in the order they happen and record the gates worked on.

| Day | Date | Gates worked on | Status | Commit | Notes |
|---|---|---|---|---|---|
| 8 | 18 to 19 Dec 2026 | P1, S1, Y1 | Done | see Day 8 log | First session under D-038. No gate passed; P1 gate problem solved independently (recall due Day 9). Course schedule recorded. First StockPilot report written by the learner: inventory_health_summary.sql, 6 of 6 queries match the expected results; 20 tests pass |

## Deliverable status

Due days are the original targets, kept for reference. Since D-038 a deliverable is due when its gates pass
(DAILY_STUDY_PLAN.md, "Later stages").

| ID | Deliverable | Original due | Status | Evidence (file or link) | Notes |
|---|---|---|---|---|---|
| DEL-01 | Repository and workspace pushed to GitHub | Day 1 | Done | https://github.com/AhmedMotwaly/stockpilot-ai (commit 27d8a58) | |
| DEL-02 | Data dictionary reviewed, questions logged | Day 6 | Done (17 Dec 2026) | DATA_DICTIONARY.md section 8 | 13 learner questions, 12 answered, 1 deferred to v2 |
| DEL-03 | Baseline skills assessment recorded | Day 6 | Done (18 Dec 2026) | SKILLS_MATRIX.md | 8-question quiz plus Days 1 to 6 work; levels agreed with the learner |
| DEL-04 | Validation and cleaning scripts for the v1 files | Day 12 | Not started | | |
| DEL-05 | Synthetic data generator v1 (six files) with tests | Day 13 | In progress (master files done, 17 Dec 2026) | src/data/generate_master_data.py | Sales, snapshots and movements still to come |
| DEL-06 | Synthetic data generator v2 (five more files) | Day 19 | Not started | | |
| DEL-07 | Data-quality checks (8 or more) and report | Day 20 | Not started | | |
| DEL-08 | SQL query set (15 or more queries, cross-checked) | Day 25 | Not started | | |
| DEL-09 | Power BI dashboard v1 (8 or more KPIs) | Day 27 | Not started | | |
| DEL-10 | Branch performance report | Day 27 | Not started | | |
| DEL-11 | ABC and XYZ module with tests | Day 31 | Not started | | |
| DEL-12 | Planning engine: safety stock, reorder point, EOQ, proposals | Day 40 | Not started | | |
| DEL-13 | Stockout and excess detection | Day 41 | Not started | | |
| DEL-14 | Calculation test suite (30 or more tests, 5 hand checks) | Day 41 | Not started | | |
| DEL-15 | Forecast module (naive, moving average, smoothing, metrics) with tests | Day 48 | Not started | | |
| DEL-16 | Forecast comparison report | Day 50 | Not started | | |
| DEL-17 | Supplier performance analysis | Day 52 | Not started | | |
| DEL-18 | Inventory exception report | Day 55 | Not started | | |
| DEL-19 | Project 3 case study draft (final version Day 88) | Day 55 | Not started | | |
| DEL-20 | App skeleton, CSV upload and dashboard page | Day 60 | Not started | | |
| DEL-21 | Forecasting and planning pages | Day 61 | Not started | | |
| DEL-22 | AI provider layer: mock provider and optional Claude provider | Day 67 | Not started | | |
| DEL-23 | AI briefing with evidence records and claim checker | Day 69 | Not started | | |
| DEL-24 | Six agent tools with Pydantic models and tests | Day 75 | Not started | | |
| DEL-25 | Agent controller with limits | Day 76 | Not started | | |
| DEL-26 | Approval workflow and audit log | Day 79 | Not started | | |
| DEL-27 | Security tests: prompt injection and secrets | Day 81 | Not started | | |
| DEL-28 | Evaluation set (40 cases) run and results recorded | Day 83 | Not started | | |
| DEL-29 | Final README, architecture diagram and documentation | Day 86 | Not started | | |
| DEL-30 | Test and evaluation report | Day 87 | Not started | | |
| DEL-31 | Power BI documentation and screenshots; Project 3 final | Day 88 | Not started | | |
| DEL-32 | Demo video (3 to 5 minutes) | Day 89 | Not started | | |
| DEL-33 | CV text, LinkedIn text, interview presentation | Day 90 | Not started | | |
| DEL-34 | Personal portfolio website on GitHub Pages | Day 90 | Not started | | Added by D-031 |

## Gate status

A gate passes on a new problem solved independently, explained, and recalled at the next session (D-038).

| Track | Gates passed | In progress | Next |
|---|---|---|---|
| P: Inventory planning and Excel | None | P1 (gate problem independent 19 Dec 2026; recall due Day 9) | P1 |
| S: SQL | None | S1 (aggregates and GROUP BY independent; WHERE with hints; gate postponed to Day 9) | S1 |
| Y: Python | None | Y1 (gate attempt with hints) | Y1 |

StockPilot parts walked through under the interview rule: database/queries/inventory_health_summary.sql
(19 Dec 2026, written by the learner). Waiting: generate_master_data.py, load_stock_to_sqlite.py, profile_stock.py,
stock_status.py.

## Backlog

Plan ideas raised during sessions, reviewed at the weekly review (rule R10).

| Date | Idea | Status |
|---|---|---|
| 18 Dec 2026 | Confirm the StockPilot differentiators (PROGRAMME_REDESIGN.md section 7a) and collect the learner's own work pain points as candidate features | Planned for Day 8 build block |
| 19 Dec 2026 | Deepen statistics inside Phase 1: probability and the normal distribution in P2; z-scores before `NORM.S.INV` in P3 (Chopra Appendix 12A, 12B); when the normal assumption fails for slow and intermittent items (Chopra Appendix 12D; Vandeput IO 4.2); correlation and its limits in P9 | Agreed with the learner; record in DAILY_STUDY_PLAN.md and DECISIONS_LOG.md when the freeze ends |
| 19 Dec 2026 | SAP in practice: SAP terms and transactions inside planning gates (purchase requisition, purchase order, info record, MRP run). Source: SAP Learning, *Business Processes in SAP S/4HANA Sourcing and Procurement* (free account); learner's SAP MM course material | Scheduled (see "Course schedule"); job-ad check 19 Dec 2026 found SAP or ERP in 7 of 11 usable postings |
| 19 Dec 2026 | "AI at work" thread from now: a short weekly block, no code yet, on using AI in analysis, checking AI output, and how agents work. Source: Hugging Face AI Agents Course, Unit 1 | Scheduled (see "Course schedule") |
| 19 Dec 2026 | Advanced agent path, corrected after the ChatGPT, Kimi and GLM reviews (replaces the six-level ladder). (A) Deterministic calculation core: planning rules tested on a hand-calculated golden dataset. (B) Tool layer: clean read-only functions with input and output schemas, structured errors, limits and an audit log from the first tool. (C) One agent with about three tools: every number comes from a tool, every recommendation cites a Rule ID, step and cost limits, an evaluation set of 20 to 30 questions; the LLM is chosen here by running two or three candidates on that set. (D) Expansion: human approval before any purchase proposal, cost and latency tracking, then MCP, retrieval or more agents only if the evaluation shows they add value. Move to the next stage only when the current stage passes its evaluation. Advanced means reliable: sourced numbers, says when data is insufficient, tested, logged, bounded. Governance rule from the learner's experience: when stock record accuracy is below a set threshold, all agent outputs are marked provisional. Courses: start with the Hugging Face AI Agents Course and SAP Learning *Business Processes in SAP S/4HANA Sourcing and Procurement*; later, when prerequisites are near: DeepLearning.AI *Agentic AI*, *MCP: Build Rich-Context AI Apps with Anthropic*, SAP *Discovering Autonomous Supply Chain Management*, SAP *Discovering AI in SAP Integrated Business Planning* (needs IBP basics) | Proposed; the learner wants an advanced agent, built gradually. Course order and timing: see "Course schedule" |
| 19 Dec 2026 | Choose the real LLM for the agent at stage C by running two or three candidates on the evaluation set (D-022 allows the mock provider only; the mock stays for tests). Check the learner's hardware before considering a local model | Decision due at agent stage C |
| 19 Dec 2026 | Job-market evidence pack: one session, 30 to 40 full postings, split by country, role, required versus preferred, language and experience | Proposed for near the end of Phase 1 |
| 19 Dec 2026 | Full course schedule: every external course, its core lessons, the gate or stage that starts it and the slot in the day. Replaces the course notes in the three rows above (SAP, "AI at work", agent path) | Agreed with the learner; see "Course schedule" below |

### Course schedule (agreed 19 Dec 2026)

Recorded here because planning files are frozen until P1, S1 and Y1 pass (D-040). At the first session after
they pass, this section moves to DAILY_STUDY_PLAN.md with a DECISIONS_LOG.md entry. Until then this file is the
record; it is read at the start of every session. Hours are estimates from the course pages, not measured.

**Slots.** Courses sit inside the existing 360-minute day; no extra hours.

| Slot | Where in the day | Length | Used for |
|---|---|---|---|
| SAP slot | Last 30 minutes of the planning and Excel block | 30 min | One SAP lesson and its simulation exercise; long lessons run over two or three sessions |
| AI slot | Last 20 minutes of the StockPilot build block | 20 min | One AI lesson |
| SQL slot | First 20 minutes of the SQL block on the day a new S gate starts | 20 min | The Kaggle tutorial for that gate; the Kaggle exercise is that gate's extra practice |
| Python block | At gate Y12 | Part of 90 min | Kaggle Pandas |
| BI slot | The SQL block after S7 passes | 50 min | Power BI (stage B) |
| Weekly review | Once | 30 min | Short overview courses |

**Rules.** One course per slot at a time. A lesson counts as done only when the learner answers three recall
questions on it at the next session. Each SAP lesson adds its SAP terms, with the Oracle equivalent where one
exists, to that day's lesson notes. Courses never block a Phase 1 gate. "Agent path A to D" means the four agent
steps in the backlog row above; they map to the programme stages as: A = stages C and D, B = start of stage F
(DEL-24), C = stage F (DEL-25 to DEL-28), D = after stage F.

**SAP track** (SAP Learning, free account; access shows only after login)

| Order | Course | Core lessons (do) | Skip or later | Starts when | Core hours |
|---|---|---|---|---|---|
| 1 | Discovering Autonomous Supply Chain Management | Both units | | First weekly review | 0.5 |
| 2 | Exploring End-to-End Business Processes in SAP (27 h 28 min in full) | Unit 1; Unit 3 (enterprise structure, master data); Unit 6 lessons on the procurement process, requisitioning, purchase orders, goods movements; Unit 7 lessons "Analyzing Demand Planning" and "Analyzing MRP"; Unit 2 (SAP AI and agents) | Unit 4 finance (Phase 2, with P20); Unit 5 HR; Unit 8 sales (optional); Unit 9 service; Unit 6 warehouse, invoices, payments (Phase 2, with P14) | Day 9 | About 6 (12 sessions) |
| 3 | Business Processes in SAP S/4HANA Sourcing and Procurement | Navigation (Fiori, SAP GUI); delineating procurement processes; organizational units; material master data (where MRP type, reorder point and safety stock are set); purchasing info record; stock versus consumable procurement; purchase requisition; purchase order from a requisition; Running MRP; generating purchase orders automatically; analytical apps; procurement overview app | Plain procurement process, business partner, material valuation, self-service, advanced transactions, contracts, source determination, invoice automation: Phase 2, with P14 and P17 | P4 passes and course 2 core is done | About 8 (16 sessions) |
| 4 | Exploring Planning Processes in SAP IBP (1 h 47 min, beginner): https://learning.sap.com/courses/exploring-planning-processes-in-sap-ibp | Both units | | P10 passes and course 3 core is done | 1.8 |
| 5 | Exploring the Tools and Features in SAP IBP (about 130 min per SAP's IBP onboarding page; link to confirm on SAP Learning) | All | | After course 4 | 2.2 |
| 6 | Discovering AI in SAP Integrated Business Planning (3 h 23 min) | Units 3 to 9 (Joule, agents, AI in demand and inventory planning, supply and exceptions) | Units 1 and 2 (strategy, ethics): optional | After course 5 | About 2.5 |
| 7 | Inventory Management and Physical Inventory in SAP S/4HANA (free status not yet checked) | Unit 1; Unit 3 (transfers between plants); Unit 4 lesson "Checking Availability and Missing Parts"; Unit 8 (physical inventory, cycle counting); Unit 9 (analytics) | Units 2, 5, 6 (optional); Units 7 and 10 (configuration, consultant work) | Phase 2, with P22 and P23 | About 12 |

Expected timing: courses 1 to 3 fill the SAP slot for most of Phase 1; courses 4 to 6 most likely start early in
Phase 2 (estimate, depends on gate pace).

**SQL, data and BI track**

| Order | Course | Lesson to gate mapping | Starts when | Notes |
|---|---|---|---|---|
| 1 | Kaggle Intro to SQL: https://www.kaggle.com/learn/intro-to-sql | Lesson 1 (BigQuery setup) and lesson 2 (SELECT, WHERE) as warm-up on Day 9; lesson 3 (GROUP BY, HAVING, COUNT) with S1 and S2; lesson 4 (ORDER BY) with S2; lesson 6 (JOIN) with S4; lesson 5 (AS, WITH) with S5 | Day 9 | Certificate at S5. The course is marked legacy; if an exercise breaks, the same task is done on database/stockpilot.db. In the exercises, the SQL inside the Python string is what matters |
| 2 | Kaggle Advanced SQL: https://www.kaggle.com/learn/advanced-sql | Lesson 1 (JOINs and UNIONs) with S5; lesson 2 (analytic functions) with S6; lesson 4 (efficient queries) after S7 | S5 | Lesson 3 (nested data) is BigQuery-only: done only for the certificate |
| 3 | Kaggle Pandas: https://www.kaggle.com/learn/pandas | Lessons 1 to 4 teach Y12; lessons 5 and 6 are Y12 practice | Y12 | Certificate |
| 4 | Microsoft Learn: Prepare data for analysis with Power BI (4 h 33 min): https://learn.microsoft.com/en-us/training/paths/prepare-data-power-bi/ | All three modules, alongside the learner's Power BI course files for DEL-09 | Stage B (S1 to S6 and P11), in the BI slot after S7 | |

**AI and agent track**

| Order | Course | Lessons | Starts when | Notes |
|---|---|---|---|---|
| 1 | Hugging Face AI Agents Course, Unit 1 (local copy: Desktop\02 Learning\Courses\HF Agents Course) | One lesson per session, with the quizzes | Day 9 | Concepts only. The hands-on lesson that builds an agent waits until Y7 (functions) passes |
| 2 | DeepLearning.AI: Agentic AI (5 modules) | Module 1 videos and quiz | After course 1 | Module 1 code example and local setup after Y7 |
| | | Module 2 (reflection) and its labs | Stage E | The SQL-with-reflection lab ties to Track S |
| | | Module 3 (tool use) and its graded lab | Agent path B | |
| | | Module 4 (evaluations, error analysis) | Agent path C | Used to design the 40-case evaluation (DEL-28) |
| | | Module 5 (planning, multi-agent) | Agent path D | |
| 3 | Claude Academy: Building with the Claude API | "Accessing Claude with the API", "Prompt evaluation", "Prompt engineering techniques" | Stage E | Hands-on steps need a paid API key. Whether to use one is the learner's decision at agent path C, together with the LLM choice (D-022). Claude never asks for the key |
| | | "Tool use with Claude", "Agents and workflows" | Agent path B and C | |
| | | "Model Context Protocol", "RAG and agentic search", "Anthropic apps" | Agent path D | "Features of Claude": optional |
| 4 | DeepLearning.AI: MCP: Build Rich-Context AI Apps with Anthropic (1 h 58 min) | All 11 lessons | Agent path D | Free during the platform beta; check before starting |

After AI courses 1 and 2 (module 1) are done, the AI slot returns to the StockPilot build until stage E.

**Course progress**

| Course | Status | Last lesson done | Next lesson |
|---|---|---|---|
| SAP: Discovering Autonomous Supply Chain Management | Not started | | Unit 1 |
| SAP: Exploring End-to-End Business Processes in SAP | Not started | | Unit 1, lesson 1 |
| Kaggle: Intro to SQL | Not started | | Lesson 1 |
| Hugging Face AI Agents Course | Not started (repository cloned 19 Dec 2026) | | Unit 1, first lesson |

## Certificates

Links and when each is taken: DAILY_STUDY_PLAN.md, "Certificates".

| Certificate | Original claim by | Status | Date earned | Certificate link |
|---|---|---|---|---|
| Kaggle: Python | Day 9 | Done (all 7 lessons) | 16 Dec 2026 | https://www.kaggle.com/learn/certification/ahmedmotwaly/python |
| Kaggle: Pandas | Day 20 | Not started | | |
| Kaggle: Intro to SQL | Day 25 | Not started | | |
| Microsoft Learn: Power BI learning paths | Day 27 | Not started | | |
| Anthropic Academy: AI Fluency | Day 69 | Done, confirmed by the learner 18 Dec 2026 | Before 18 Dec 2026 | Certificate file in the learner's records |
| Anthropic Academy: Building with the Claude API | Day 76 | Not started | | |
| AIGPE Lean Six Sigma White Belt | Outside the programme | Done, confirmed by the learner 18 Dec 2026 | Before 18 Dec 2026 | Certificate file in the learner's records |
| Optional: Microsoft PL-300 | Learner's choice | Not decided | | |

## Session log

Copy this block for each session. Newest on top.

### Day 8, 18 to 19 Dec 2026
- Topics studied: P1 demand variation (mean, standard deviation, coefficient of variation; Chopra 12.2); Y1
  variables, arithmetic and print; S1 COUNT, SUM, AVG, MIN, MAX with and without GROUP BY, COUNT(*) against
  COUNT(column), WHERE as a filter, comparison operators, > against >=, execution order FROM, WHERE, GROUP BY,
  SELECT, and categories that disappear after WHERE.
- Exercises completed: Y1 exercises 1 and 2 and the gate attempt; P1 walkthrough and gate problem; S1 predictions,
  GROUP BY queries, WHERE ladder, WHERE with GROUP BY; StockPilot report R1 to R6 with an interview on it.
- Code developed (files): database/queries/inventory_health_summary.sql (queries written by the learner),
  practice/y1_stock_value.py, practice/y1_ex2.py, practice/p1_demand_variation.xlsx, docs/lessons/day-08.md.
  Course schedule recorded in this file ("Course schedule", agreed 19 Dec 2026).
- Tests run and result: pytest 20 passed (19 Dec 2026). inventory_health_summary.sql run with sqlite3: all six
  results match the expected values written in the file.
- Problems encountered and fixes: the S1 gate was set after one example and needed WHERE, which had not been
  taught; the learner said the session felt like exams. Gate postponed; WHERE taught step by step (rule saved:
  teach first, gate last). SQL typed straight into PowerShell without sqlite3 gave "not recognized"; fixed by the
  learner. The report first printed nothing because each query sat on a "-- TODO:" comment line; queries moved to
  their own lines. R6 first grouped by category (5 rows summing to 7); fixed to one row after one question.
- Git commits (hash and message): to be added at commit.
- Knowledge gaps: WHERE (new, used with hints); explaining > against >= in exact terms; choosing when a question
  needs GROUP BY; Y1 written without hints.
- Next exact task: see "Current position".
- Time spent (minutes): not recorded exactly (two sessions).

### Programme review and redesign, 18 Dec 2026 (not a study day)

- What happened: the learner said six days gave only basics and that design reviews felt like teaching Claude. He
  shared six external AI reviews of the method. A no-help diagnostic set the real starting levels (LEARNING_LOG.md).
  The programme was redesigned and approved as D-038 (docs/PROGRAMME_REDESIGN.md).
- Decisions by the learner: 6 hours per study day; end date by mastery; planning, Excel and SQL first; StockPilot as
  a joint build with no per-file Claude labels; procurement and business-terms topics kept as gates P12 to P18.
- Files changed: DECISIONS_LOG.md, CLAUDE.md, DAILY_LESSON_TEMPLATE.md, MASTER_PROGRAMME.md, DAILY_STUDY_PLAN.md,
  SKILLS_MATRIX.md, PROGRESS_TRACKER.md, LEARNING_LOG.md, README.md, docs/lessons/day-03.md (four corrections),
  docs/PROGRAMME_REDESIGN.md, practice/diagnostic/task1_python.py.
- Later the same day: D-039 maps all MSc courses and other course material to gates; new gates P32 and P33;
  candidate features 6 to 9. D-040 then split the plan into Phase 1 (MVP) and Phase 2 (backlog), froze planning
  documents until P1, S1 and Y1 pass, and confirmed the AI Fluency and Lean Six Sigma White Belt certificates.
- Next task: Day 8, first session under D-038.

### Day 6, 13 to 18 Dec 2026
- Topics studied: keys, dates and relationships in a dataset; Git branches and commit messages; reading a data dictionary; master data, item hierarchy, sellable unit vs supplier pack, lifecycle status, regional warehouses, lead time per supplier and warehouse, MOV vs MOQ, gross margin vs markup; procurement gaps (three-way match, landed cost, price breaks, fill rate); SQL: calculated columns, WHERE on a formula, AND with two conditions, GROUP BY with SUM and COUNT, sorting by an aggregate.
- Exercises completed: dictionary review (Q-01 to Q-13); generator run and seed test; SQL Q1 days of cover, Q2 non-moving stock, Q3 units per category, Q4 items per category, Q5 value per category (5 of 5); Excel pivot with sum and count; baseline quiz (8 questions).
- Code developed (files): src/data/generate_master_data.py, tests/test_generate_master_data.py, database/queries/day06_exercises.sql, SKILLS_MATRIX.md, docs/lessons/day-06.md; DATA_DICTIONARY.md, DECISIONS_LOG.md (D-035 to D-037), BUSINESS_RULES.md (BR-18 to BR-20), DAILY_STUDY_PLAN.md.
- Tests run and result: pytest 20 passed (18 Dec 2026). day06_exercises.sql gives the expected rows for Q1 to Q5 (branch total 9111.4).
- Problems encountered and fixes: SQLite returns a wrong label instead of an error when a column is selected without GROUP BY (Kitchen shown with the branch total 3087), and sorts by one row's value when ORDER BY names a plain column after GROUP BY. Agreed rule: write portable SQL that also runs on Oracle and SQL Server. Explanations with stacked tables confused the learner; switched to plain sentences; GROUP BY finally clicked when the same totals were built in an Excel pivot first (Rows = GROUP BY, Values = SUM or COUNT, empty Rows = no GROUP BY).
- Git commits (hash and message): 9755ac8, 89d9e3e, 67b1b37, c91e6fa (17 Dec 2026).
- Knowledge gaps: SUMIF and SUMIFS (forgotten); reorder point with safety stock; naive forecast and moving average; SCOR process names; GROUP BY (understood through the pivot, needs practice); join fan-out (parked); condition on the wrong column in WHERE (improving: Q1 first attempt filtered on demand instead of days of cover).
- Next exact task: lag review, then Day 8.
- Time spent (minutes): not recorded exactly (several sessions).

### Day 5, 7 to 12 Dec 2026
- Topics studied: supplier to warehouse to store flow; movement ledger; two rows per transfer, in-transit stock and open transfers; master vs transaction data; SQL: SELECT, FROM, WHERE, AND, SUM, COUNT, AS, ORDER BY, DESC, CREATE TABLE, INSERT, DROP TABLE, NULL vs 0; roles of Python, pandas, SQL and SQLite; original file vs database copy; days of cover, excess units, stock value, net quantity vs net value variance.
- Exercises completed: five SQL questions on the movement ledger (5 of 5); eight queries on stock_snapshot.
- Code developed (files): scripts/load_stock_to_sqlite.py, tests/test_load_stock.py, database/queries/day05_first_queries.sql, database/practice/day05_ledger_setup.sql, docs/lessons/day-05.md; D-034 in DECISIONS_LOG.md and DAILY_STUDY_PLAN.md.
- Tests run and result: pytest 11 passed (12 Dec 2026). Load script: 20 of 20 rows on the clean file; the planted file is refused on an empty unit_cost and saves no rows.
- Problems encountered and fixes: the first explanation of DROP TABLE had too many ideas at once (redone with one idea, then shown by deleting the database and loading it again); unclear Arabic wording caused a COUNT/SUM mix-up and a wrong sort column (tasks are now written in English first).
- Git commits (hash and message): feat: add day 5 sqlite load script and first queries (see git log).
- Knowledge gaps: condition on the wrong column in WHERE (open); exact text values in quotes (open); reading pandas code (improving).
- Next exact task: Day 6, what a good dataset needs, then Git branches and generator v1.
- Time spent (minutes): not recorded exactly (several sessions).

### Day 4, 3 to 5 Dec 2026
- Topics studied: master vs transaction vs state; unit of measure and pack size; receiving controls (tolerance, ASN, three-way match, data owner); six data quality dimensions and the three-question test; cause vs symptom; error direction; placeholder values; error vs warning, report and never delete; preventive vs detective controls; netting at three levels (count value, branch transfers, stock buckets) and checking at the lowest grain; incentives behind data errors; Python exceptions (try/except, common types); pandas read_csv, head, info, dtypes; JSON.
- Exercises completed: Block 1 question sets; seven failure points discussed from practice; exceptions and pandas checks; break-the-file exercise (zero cost caught, wrong quantity passed as an Accuracy error).
- Code developed (files): scripts/profile_stock.py, tests/test_profile_stock.py, data/sample/day04_planted_problems.csv, data/sample/day04_bad_count.csv, data/sample/day04_missing_cost.csv, scripts/practice/day04_exceptions.py, day04_pandas_intro.py, day04_pandas_info.py, day04_info_missing.py, docs/lessons/day-04.md; requirements.txt pinned; D-030 in DECISIONS_LOG.md and the Language section of CLAUDE.md.
- Tests run and result: pytest 7 passed (5 Dec 2026). Profiler: 5 report lines for 4 planted problems (the duplicate is shown on both lines); 0 on the clean Day 3 file; a missing file is handled.
- Problems encountered and fixes: pandas not installed in .venv (installed 3.1.2, pytest 9.2.0); ModuleNotFoundError in a new window because .venv was not active; pandas did not click after read_csv, head and info; to be re-taught from an Excel anchor. The easy-to-hard question sets worked and stay.
- Git commits (hash and message): feat: add day 4 profiling script with planted-problem tests (see git log).
- Knowledge gaps: pandas overall (open, learner says not understood); Validity vs Accuracy (open); reading info() Non-null count (improving).
- Next exact task: Day 5 - supplier to warehouse to store flow, then SQL basics on SQLite.
- Time spent (minutes): about 420 across three sessions.

### Day 3, 1 to 2 Dec 2026
- Topics studied: inventory turnover (BR-10), days of inventory (BR-11), the ratio aggregation trap, availability (in-stock rate, demand-weighted, line fill, order fill), stock record accuracy and the netting trap, phantom inventory, the turnover-availability diagnostic grid, days of cover and excess (BR-13); Python lists, zero-based indexing, `len()`, `for` over a list, running totals, dictionaries, `import`, `with open`, `csv.DictReader`, `int()` and `float()`, guarding a division.
- Exercises completed: six concept questions answered correctly (index, loop variable, running total, dictionary key, row count, int vs float); the `NO DEMAND` question answered correctly; hand check of the first three SKUs (1,839.50 EUR) matched the script.
- Code developed (files): data/sample/day03_stock_sample.csv, scripts/practice/day03_stock_value.py, docs/lessons/day-03.md.
- Tests run and result: no test suite yet (starts Day 8). Script run 2 Dec 2026: 20 rows printed, total stock value 9,111.40 EUR, hand check matched on the sampled rows.
- Problems encountered and fixes: the first Day 3 attempt was too dense and was abandoned, and the technical block was restarted from lists (see DECISIONS_LOG if recorded); the two files from that attempt (scripts/practice/day03_lists_dicts.py, day03_read_csv.py) use functions that had not been taught and are left uncommitted; `avg_daily_demand` of 0 for SKU0016 and SKU0017 would have raised ZeroDivisionError and stopped the script at row 16, fixed with an `if demand > 0:` guard that reports NO DEMAND; the claude-mem plugin worker was unreachable and repeated a hook warning throughout the session (an attempt to restart it was blocked pending the learner's permission).
- Git commits (hash and message): 7550430 feat: add day 3 stock value script and certificate checkpoints.
- Knowledge gaps: SKU codes written with the wrong number of digits (see table).
- Next exact task: Day 4 — demand patterns, then Python functions in the seven-step style.
- Time spent (minutes): about 270 across two sessions.

### Day 2, 24 Nov 2026 (started evening of 23 Nov)
- Topics studied: SKU, on hand, on order, reserved, available, inventory position, lead time, service level; reserved > on hand as a data-quality signal; censored demand after stockouts; Python variables, int/float, if/elif/else, for loops, positional vs keyword arguments.
- Exercises completed: day02_conditions.py, day02_loops.py; 10 small problems (Groups 1 to 3, the last in day02_reading.py); Problem 8 explained back as a value trace.
- Code developed (files): src/utils/stock_status.py, scripts/practice/day02_conditions.py, day02_loops.py, day02_reading.py, docs/lessons/day-02.md.
- Tests run and result: stock_status.py 6 of 6 PASS (run 24 Nov 2026).
- Problems encountered and fixes: SyntaxError from lesson text pasted into a .py file (removed); IndentationError "unexpected indent" in the Python shell, which made a loop result show 0 (fix: multi-line code goes in files).
- Git commits (hash and message): 021a9ed docs: add D-027 logistics topics and D-028 AI-first coding rule; feat: add day 2 stock_status function and practice scripts.
- Knowledge gaps: positional arguments (closed); reading multi-line code (open, see table).
- Next exact task: Day 3 — inventory KPIs supply chain block, then functions, lists, dictionaries and the csv module.
- Time spent (minutes): not recorded exactly (split across two evenings).

### Day 1, 23 Nov 2026
- Topics studied: SCOR model (7 processes) and where inventory control sits; PowerShell basics; Python virtual environment; first Git commands; GitHub via gh CLI.
- Exercises completed: 5 read-only terminal tasks (pwd, Get-ChildItem -Force, git log, git config --list, git show); first LEARNING_LOG.md entry.
- Code developed (files): LICENSE, CHANGELOG.md, LEARNING_LOG.md, docs/lessons/day-01.md; DECISIONS_LOG.md (D-026), PROGRESS_TRACKER.md updated.
- Tests run and result: none yet (test suite starts Day 8).
- Problems encountered and fixes: interrupted venv rebuilt; gh PATH needs VS Code restart; stray mistyped file removed; git config read-vs-set syntax clarified.
- Git commits (hash and message): 27d8a58 docs: initial project documentation, licence and gitignore; + chore commit for lesson notes and tracker.
- Knowledge gaps: none logged.
- Next exact task: Day 2 — write stock_status returning OK, REORDER or STOCKOUT.
- Time spent (minutes): ~270.

```
### Day N, date
- Topics studied:
- Exercises completed:
- Code developed (files):
- Tests run and result:
- Problems encountered and fixes:
- Git commits (hash and message):
- Knowledge gaps:
- Next exact task:
- Time spent (minutes):
```

## Knowledge gaps

| Date | Gap | Planned fix | Closed on |
|---|---|---|---|
| 24 Nov 2026 | Did not know which argument each number in `stock_status(200, 50, 0, 100)` matched | Explained positional vs keyword arguments and `help()` | 24 Nov 2026 |
| 24 Nov 2026 | Multi-line scripts feel like hard-to-remember algorithms | Four-pattern reading method (Store, Decide, Repeat, Running total); read the print line first; one predict-then-run reading exercise each day | |
| 24 Nov 2026 | Exact boundary (`<=`) missed when predicting by hand | Check the "at" case in every prediction | |
| 2 Dec 2026 | SKU code written as SKU00016 instead of SKU0016 | Copy identifiers from the file, never from memory; a wrong key raises KeyError or silently skips the SKU | |
| 5 Dec 2026 | Validity vs Accuracy labels mixed (Validity used as the default answer) | Three questions in order: empty? visibly wrong from the desk? differs from reality? | |
| 5 Dec 2026 | Reading info(): Non-null count vs row count | Compare the two numbers; met again in the Kaggle Pandas course (Days 15 to 20) | |
| 12 Dec 2026 | SQL condition on the wrong column, or text that does not match exactly (`Personal_care`) | Before running: name the column the question is about; copy text values from the data | |
| 13 Dec 2026 | Row duplication when a join key repeats in the other table (fan-out); explained with tables, not understood, parked at the learner's request | Re-teach hands-on with SQL JOIN on two tiny tables so the doubled total shows on screen; do not raise it before then | |

## Problems and fixes

| Date | Problem | Cause | Fix |
|---|---|---|---|
| 23 Nov 2026 | SyntaxError in day02_conditions.py | Lesson text pasted into the .py file | Kept only code and comments |
| 24 Nov 2026 | IndentationError: unexpected indent; loop total showed 0 | Spaces at the `>>>` prompt; the loop never ran | Run multi-line code from a file, not the shell |
| 1 Dec 2026 | Day 3 lesson too dense; one programme day was taking several real days | Long technical paragraphs and too many concepts per response | Teaching style changed: simple Egyptian Arabic in session, one concept per response, seven-step sequence, wait for an answer; repository content stays in English |
| 2 Dec 2026 | ZeroDivisionError risk on days of cover | `avg_daily_demand` is 0 for SKU0016 and SKU0017 | Guard the division with `if demand > 0:` and report NO DEMAND, which is also the correct business answer for dead stock |
| 5 Dec 2026 | ModuleNotFoundError: No module named 'pandas' | New PowerShell window without .venv active | Run .\.venv\Scripts\Activate.ps1 first in every new window |
| 5 Dec 2026 | pandas not understood after the Day 4 lessons | Jumped from Python basics to pandas without showing what pandas is; no anchor in Excel | Re-teach pandas from Excel equivalents, keeping easy-to-hard question sets |

## Weekly assessments

| Week | Quiz score | Milestone checklist | Comment |
|---|---|---|---|
