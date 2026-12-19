# Skills matrix

Scale: 0 none, 1 basic awareness, 2 working use with help, 3 independent use, 4 can teach and review.

Current levels are self-reported from the background statement. They are confirmed or corrected by the baseline
quiz on Day 6 (DEL-03). Update the "Measured" columns at each phase review.

Since D-038 (18 Dec 2026), levels move only when skill gates pass. Gate status is kept in PROGRESS_TRACKER.md,
"Gate status"; gates are listed in DAILY_STUDY_PLAN.md. The 18 Dec 2026 diagnostic (LEARNING_LOG.md) showed
that Python writing ability is 0 even though Python reading was rated 1.

| Area | Current (self-reported) | Measured Day 6 | Target Day 90 | Evidence required | Assessment method |
|---|---|---|---|---|---|
| Supply chain management (SCOR, flows, KPIs) | 2 | 2 | 3 | SCOR mapping of StockPilot in README; KPI tree | Saturday quizzes; explain the SCOR map in 5 minutes |
| Inventory management | 3 (operational) | 3 | 3 | KPI and exception modules; Project 2 | Hand checks of KPIs; branch report review |
| Inventory planning (safety stock, ROP, EOQ) | 1 | 0 (diagnostic 18 Dec 2026) | 3 | Planning engine with tests (DEL-12, DEL-14) | 5 hand calculations match code within 0.01 |
| Demand forecasting | 1 | 0 | 2 to 3 | Forecast module and Project 3 | Chronological split; method beats naive on WAPE for most smooth SKUs |
| Python | 1 | 1 (reading); 0 (writing, diagnostic 18 Dec 2026) | 2 to 3 | Gates Y1 to Y12; planning functions the learner writes in src/ | Write a function from a blank file; fix a planted bug in 15 minutes |
| SQL | 1 | 1 | 3 | 15 or more queries in database/queries/ | Timed 10-question test with joins, CTEs, windows |
| Data analytics (pandas, Excel, Power Query) | 2 | 1 | 3 | Data-quality report; Saturday Excel tasks | Reproduce dashboard numbers in Excel |
| Power BI and DAX | 1 | 0 | 2 to 3 | Project 2 with measure notes | Explain each measure; numbers match Python |
| Applied AI (LLM calls, structured output, evidence) | 1 | 0 | 2 | AI briefing with claim checker | Zero unsupported numbers in 10 briefings |
| AI agents (tool calling, limits, approval) | 0 | 0 | 2 | Agent, tools, evaluation results | 40-case evaluation; explain the agent loop |
| Software development (Git, venv, structure) | 1 | 1 | 2 | Commit history, clean-clone install | Clean clone runs with README steps only |
| Testing and documentation | 1 | 1 | 3 | Test suite, TESTING_AND_EVALUATION.md results | Test count, pass rate, honest limits section |

## Skill evidence log

| Date | Skill | Evidence | Level change |
|---|---|---|---|
| 18 Dec 2026 | All areas | Baseline quiz (8 questions) plus work from Days 1 to 6, levels agreed with the learner (DEL-03). SCOR process names not recalled. Count variance correct (-8 units, -24 EUR), causes not given. Reorder point: lead-time demand 50 correct, safety stock not added (70 expected). Naive forecast and moving average not known. SUMIF not recalled. Power BI used once in a course, not since. Applied AI and agents not yet studied. SQL: 5 queries written by hand with step-by-step help; GROUP BY needed re-teaching through an Excel pivot. Excel pivot (sum and count) built alone. | Baseline set |
| 18 Dec 2026 | Python, SQL, Excel, planning | No-help diagnostic (LEARNING_LOG.md): Python loop and dictionary access not able; SQL SELECT/WHERE and GROUP BY independent, new COUNT combination partial; SUMIF partial; reorder point, forecasting, ABC and service level not known | Python writing 0; inventory planning 0 |
| 19 Dec 2026 | SQL, Python, inventory planning | Day 8 (LEARNING_LOG.md). SQL: aggregates and GROUP BY independent; WHERE taught and used with hints; first project file database/queries/inventory_health_summary.sql (6 queries, all match the expected results). Python: Y1 exercise 1 independent, gate with hints. Planning: P1 gate problem independent, recall due at the next session. No gate passed yet | No change |

Link to roles: see [CAREER_ROADMAP.md](CAREER_ROADMAP.md) section 2.
