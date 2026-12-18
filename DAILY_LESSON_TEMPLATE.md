# Daily lesson template

Every session uses this structure (D-038). Claude Code fills it from [DAILY_STUDY_PLAN.md](DAILY_STUDY_PLAN.md),
saves the notes as `docs/lessons/day-NN.md`, and updates [LEARNING_LOG.md](LEARNING_LOG.md),
[SKILLS_MATRIX.md](SKILLS_MATRIX.md) and [PROGRESS_TRACKER.md](PROGRESS_TRACKER.md). Full rules:
[docs/PROGRAMME_REDESIGN.md](docs/PROGRAMME_REDESIGN.md).

## Session format (360 minutes, plus a 10-minute break after each block)

| Block | Minutes | Content |
|---|---|---|
| Recall check | 15 | Earlier skills, no notes |
| Inventory planning and Excel | 100 | One planning concept from the book, calculated by the learner in Excel |
| SQL | 50 | One SQL skill on stock data |
| Python | 90 | One Python skill, written by the learner |
| Independent task | 30 | One new problem combining today's skills; no hints for the first 15 minutes |
| StockPilot build | 60 | Joint build under the interview rule |
| Log and Git | 15 | Task levels, gate status, commit |

## Learning cycle for each concept

1. Understand: plain explanation, store or warehouse situation first, book chapter named.
2. See: one small worked example, every symbol explained.
3. Predict: the learner predicts the result; data shown first.
4. Practise: three to five graded exercises, easy to hard, written by the learner.
5. Apply: a new problem from a blank file or blank cell.
6. Verify: hand calculation; for Python, a test the learner writes.
7. Retain: recall check next session and one week later.

## Lesson notes structure

```
# Day NN, date: gates worked on

## 1. Gates and objectives
- Gate IDs (for example P3, S2, Y4) and what passing looks like

## 2. Recall check
- Questions asked and result for each (Independent / With hints / Full solution)

## 3. Inventory planning and Excel
- Business problem, concept, book chapter, worked example, the learner's formulas and results

## 4. SQL
- Skill, worked example, the learner's queries and results

## 5. Python
- Skill, worked example, the learner's code and output

## 6. Independent task
- Task, the learner's solution, level

## 7. StockPilot build
- What was built, who wrote which part, what the learner explained

## 8. Common errors met today
| Error message | Cause | Fix |

## 9. Gate status
| Gate | Status | Evidence |

## 10. Next session
- Gates to continue or start, recall topics
```

## Hint ladder

1. A question that points at the problem.
2. The name of the concept needed.
3. Pseudocode in plain words.
4. One missing line.
5. Full solution, only after a real attempt; then the learner rewrites it from memory.

## Rules

1. The learner writes Python, SQL and Excel himself. Claude explains, reviews and gives hints.
2. Every task is recorded as Independent, With hints or Full solution.
3. A gate passes on a new problem solved independently, explained, and recalled at the next session.
4. Business problem first; supply chain concepts from the named book chapter.
5. Exact PowerShell commands with expected output. When a command fails, stop and troubleshoot.
6. Never claim code was tested unless it ran.
7. No conclusion stronger than the data; assumptions labelled.
8. No plan changes during a session; ideas go to the backlog.
