# Decisions log

Important decisions and why they were made. Never change an approved decision silently: add a new entry that
references the old one. Related: [MASTER_PROGRAMME.md](MASTER_PROGRAMME.md), [RISKS_AND_RECOVERY.md](RISKS_AND_RECOVERY.md).

## Decisions

| ID | Date | Decision | Reason | Status |
|---|---|---|---|---|
| D-001 | 22 Nov 2026 | Programme frame: 90 days, 23 Nov 2026 to 20 Feb 2027, 78 study days, 351 hours | Approved programme | Approved |
| D-002 | 22 Nov 2026 | Daily split 45/75/90/30/30 minutes (270) | Earlier split added up to 300 minutes | Approved |
| D-003 | 22 Nov 2026 | German and job applications 45 minutes daily, outside the 351 hours | Permit deadline and job search continue | Approved |
| D-004 | 22 Nov 2026 | Saturday SQL and Excel practice inside the 30-minute exercise block | No extra hours | Approved |
| D-005 | 22 Nov 2026 | Three projects: StockPilot AI, Power BI dashboard, forecasting case study | Approved scope | Approved |
| D-006 | 22 Nov 2026 | Six agent tools, one controlled agent, no multi-agent design | Simpler to test and explain | Approved |
| D-007 | 22 Nov 2026 | Python performs all calculations; evidence record for every number | Prevent invented numbers | Approved |
| D-008 | 22 Nov 2026 | Human approval mandatory; no purchase orders, no supplier contact | Safety and realism | Approved |
| D-009 | 22 Nov 2026 | Mock AI provider is the default; Claude API optional and approved per expense | Budget 50 EUR | Approved |
| D-010 | 22 Nov 2026 | Claude Code is the development assistant | User approval 22 Nov 2026 | Approved |
| D-011 | 22 Nov 2026 | Synthetic data only; dataset built in two stages (Day 13 and Day 19) | Phase 1 load | Approved |
| D-012 | 22 Nov 2026 | Day 54 (15 Jan 2027) evidence checkpoint; Day 55 deliverables counted as partial | Correct milestone statement | Approved |
| D-013 | 22 Nov 2026 | Added src/approval/, src/reporting/ and database/queries/ to the starting folder list | Keep approval and reporting separate from AI code, as the architecture requires; keep saved SQL with the database files instead of a new top-level folder | Approved 22 Nov 2026 |
| D-014 | 22 Nov 2026 | Progress files: PROGRESS_TRACKER.md and DECISIONS_LOG.md replace PROGRESS.md and DECISIONS.md from the earlier prompt | Final modification lists these names | Approved |
| D-015 | 22 Nov 2026 | LEARNING_LOG.md, CHANGELOG.md and lesson notes in docs/lessons/ are created on Day 1; test results live in TESTING_AND_EVALUATION.md section 9 | Avoid empty files before they are needed | Approved 22 Nov 2026 |
| D-016 | 22 Nov 2026 | Evaluation set expanded to 40 cases | Final modification | Approved |
| D-017 | 22 Nov 2026 | Safety stock rules: fixed and variable lead time; service by cycle service level; fill rate reported separately | Master prompt Part 8 | Approved |
| D-018 | 22 Nov 2026 | Supplier orders planned at WH01 from total demand; branch transfer suggestions optional | Keeps version 1 manageable | Approved |
| D-019 | 22 Nov 2026 | Phase tags v0.1 to v0.6 and v1.0 | Consistent release points | Approved 22 Nov 2026 |
| D-020 | 22 Nov 2026 | warehouse_activity.csv added on Day 19 for the productivity KPI in Project 2 | Project 2 needs a workload table | Approved 22 Nov 2026 |
| D-021 | 22 Nov 2026 | Claude Code runs on the user's Claude Pro plan. No Console or API billing | User answer to O-001 | Approved |
| D-022 | 22 Nov 2026 | No Claude API use. The mock provider is the only live provider. The Claude provider is still written on Day 67 and tested with a fake client, never called live. The 40-case evaluation runs in mock mode only | User answer to O-002. A Pro subscription does not include API usage | Approved |
| D-023 | 22 Nov 2026 | CV fact: the eXtra network was 3 stores and 1 distribution center. The 55-store figure is removed. The Amazon 20 percent error-reduction figure is removed (not confirmed) | User answer to O-004 | Approved |
| D-024 | 22 Nov 2026 | Days 33 (25 Dec 2026) and 40 (1 Jan 2027) stay study days | User answer | Approved |
| D-025 | 22 Nov 2026 | Added CLAUDE.md so Claude Code reads the programme rules at the start of every session | Claude Code loads CLAUDE.md automatically; keeps lessons consistent across sessions | Approved with this log |
| D-026 | 23 Nov 2026 | Repository licence is MIT. LICENSE file added at the project root on Day 1 | Simple, open, portfolio-friendly; anyone may reuse the code with attribution. Closes O-003 | Approved by learner 23 Nov 2026 |
| D-027 | 23 Nov 2026 | Five 45-minute supply chain blocks changed to cover logistics and procurement: Day 51 TCO and supplier scorecards; Day 62 returns and reverse logistics; Day 72 transport modes and freight; Day 73 Incoterms 2020; Day 74 customs documents and landed cost. Build, technical and exercise blocks unchanged. Total hours unchanged | Daily plan was light on logistics; these topics come up in interviews. Replaced blocks repeated topics already covered in Phases 3 and 4 | Approved |
| D-028 | 24 Nov 2026 | AI-first coding: Claude Code writes all Python. The learner directs, runs, reads, tests and explains each file. SQL queries and Excel formulas stay hand-written. Replaces the rule that the learner writes 5 to 10 lines of core logic | Writing Python from scratch was too hard and slowed progress. Analyst interviews still test SQL and Excel live, so those stay manual | Approved by learner 24 Nov 2026 |
| D-029 | 24 Nov 2026 | Six free certificates added as checkpoints inside the technical block: Kaggle Python, Pandas, Intro to SQL; Microsoft Learn Power BI badges; Anthropic Academy AI Fluency and Building with the Claude API. PL-300 added as optional and paid. No extra hours | Project gives no certificate; learner wants recognised proof alongside the portfolio | Approved by learner 24 Nov 2026 |
| D-030 | 3 Dec 2026 | Teaching style changed from Day 3: lessons are explained in simple Egyptian Arabic in the session, one concept per response, a fixed seven-step sequence per concept, and 4 to 6 questions per section from easy to hard. A wrong answer is re-explained with a simpler, different example. Explanations may be long and detailed as long as they stay easy to follow. Everything committed to the repository stays in English | Day 2 and the first Day 3 attempt were too dense and in a second language, so one programme day took several real days. The repository is a portfolio that recruiters may read | Approved by learner 3 Dec 2026 |
| D-031 | 5 Dec 2026 | Add DEL-34: a one-page personal portfolio website on GitHub Pages (free). Content: headline, about me (inventory career to data and AI), three case studies written as problem, approach and result with simulated numbers, the demo video, Power BI screenshots, tools, certificates, and a contact section (email, LinkedIn, GitHub, CV). Plain and fast; no heavy animation. Content drafted in the Day 85 to 89 documentation blocks and published on Day 90 with DEL-33. No extra hours; if Day 90 runs out of time it moves to the first week after the programme. Claude Code builds the page; the learner chooses content and look. Same rules as the repository: no employer names, simulated results labelled, CV facts only from CAREER_ROADMAP.md section 3 | One link on the CV and LinkedIn that shows the whole project to a recruiter. Idea taken from a designer portfolio video, adapted for analyst roles, where business results matter more than visual effects. Built last because it presents finished work | Approved by learner 5 Dec 2026 |
| D-032 | 7 Dec 2026 | Nine 45-minute supply chain blocks replaced with topics missing from the programme: Day 22 omnichannel fulfilment; Day 24 supply chain finance (cash-to-cash, working capital); Day 25 warehouse operations and KPIs; Day 59 DRP and multi-echelon inventory; Day 60 S&OP; Day 66 distribution network design and cross-docking; Day 68 bullwhip effect and the Beer Game; Day 86 Lean, Six Sigma and Theory of Constraints; Day 87 supplier strategy (Kraljic, 3PL). Book references are noted in the lesson notes as optional reading. Build, technical and exercise blocks unchanged. Total hours unchanged | Gap check of all 90 supply chain blocks against standard supply chain texts and MSc curricula: these topics appear in most programmes and in planner and analyst interviews. The replaced blocks repeated earlier topics or were documentation topics | Approved by learner 7 Dec 2026 |
| D-033 | 7 Dec 2026 | Two more 45-minute supply chain blocks replaced: Day 64 optimisation with linear programming and Excel Solver (warehouse-to-store transport problem); Day 88 project management (scope, Gantt, critical path, risk register, Agile and Scrum, using this programme as the case). Three topics added inside existing D-032 blocks: negotiation basics on Day 87, sustainability trade-offs on Day 66, WMS, TMS and RFID on Day 25. Build, technical and exercise blocks unchanged. Total hours unchanged | Comparison with six MSc supply chain curricula (Houston, Washington Foster, Galala/ASU, a Saudi MSc, a BULM MS, Saint Louis): project management appears in all six and optimisation or simulation in three, and neither was in the programme. Day 64 repeated Day 65 and Day 88 repeated Day 89 | Approved by learner 7 Dec 2026 |
| D-034 | 7 Dec 2026 | Three topics added inside existing 45-minute supply chain blocks: Day 46 Holt's method for trend; Day 66 centre of gravity method for warehouse location; Day 82 planner decision biases when approving AI proposals. Lesson notes for days that overlap the learner's completed MSc courses cite the matching course and unit as review material. No blocks replaced. Total hours unchanged | Second gap check against four more curricula (MIT MicroMasters SCM, ASCM CPIM, Georgia Tech MS SCE, Michigan State MS SCM) and the learner's own MSc course books. The programme already covered the curriculum topics; these three appear in the learner's MSc and fit existing blocks. Capacity planning and production scheduling were left out as manufacturing topics outside a retail inventory analyst role | Approved by learner 7 Dec 2026 |

## Open items

| ID | Question | Answer (22 Nov 2026) |
|---|---|---|
| O-001 | Claude Code access and cost | Claude Pro plan. See D-021 |
| O-002 | Claude API spending | None. Mock mode only. See D-022 |
| O-003 | Licence for the repository | Closed: MIT chosen on Day 1. See D-026 |
| O-004 | 55-store and Amazon 20 percent figures | 3 stores and 1 distribution center; both figures removed. See D-023 |
| O-005 | Approve D-013, D-015, D-019, D-020 | Approved |
| O-006 | Days 33 and 40 on public holidays | Keep. See D-024 |

## Change template

```
| D-0NN | date | Decision | Reason | Replaces D-0xx |
```
