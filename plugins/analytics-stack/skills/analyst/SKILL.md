---
name: analyst
description: "Serves as the entry point and router for the analytics-stack. Classifies a data or analytics question (lookup, why-did-it-move, experiment, retention, funnel, segmentation, trend, metric definition, reconciliation, dashboard, communicate, QA), answers quick lookups and general analyses itself, and hands specialised work to the matching skill. Holds every answer to one checkable format: answer first, definition, the SQL or calculation behind each number, confidence, at most two caveats. Also runs Learn mode, teaching any analytics method step by step with a worked example and practice questions. Use for \"/analyst\", \"analyze this\", \"how many...\", \"help me with this data question\", \"where do I start?\", or when the user says learn, teach me, quiz me, or practice for any analytics method. Specialist skills take over once the question type is clear."
argument-hint: "<question> | learn <topic>"
---

# Analyst

> **Paths and outputs:** `scripts/`, `references/` and `assets/` paths in this skill are relative to this skill's own folder (the base directory shown when the skill loads), not to the working directory. Run scripts by their full path, e.g. `python3 "<skill-folder>/scripts/<script>.py" ...`, from any directory. Write generated files (CSVs, charts, reports) to `analysis-output/` in the working directory (create it if missing), never inside the plugin folder. Python packages: see the plugin's `requirements.txt`.

Entry point of the stack. Classify the question, route it, and hold every answer to the same format.

## 1. Classify and route

Read the question, then pick one row. If two rows fit, start with the earlier stage.

| Type | Signals | Route |
|---|---|---|
| Lookup | "how many", "what was X last month" | Answer here (section 2); write the query with `sql` |
| Why-did-it-move | dropped, spiked, "why is X down" | `metric-movement-explainer` |
| Experiment | A/B, variant, sample size, "did it win", "is it significant" | `experiments` |
| Retention | cohorts, churn curve, "are users sticking" | `cohort-analysis` |
| Funnel | steps, drop-off, checkout, onboarding conversion | `funnel-analysis` |
| Segmentation | personas, RFM, clusters, "which customers" | `segmentation-analysis` |
| Trend | seasonality, forecast, anomalies in a series | `time-series-analysis` |
| Metric definition | "how is X calculated", MRR/LTV/NRR, North Star | `business-metrics` (compute) / `data-definitions` (codify) |
| Reconciliation | two sources disagree | `metric-reconciliation` |
| Dashboard | build or spec a dashboard | `dashboard` |
| Communicate | exec summary, story, deck, chart, weekly update | `data-storytelling` / `visualization` / `recurring-report` |
| QA | "check my work", "can I trust this" | `analysis-qa`, then the `analysis-reviewer` agent for an independent pass |

Gates before any route: a vague or multi-part ask goes to `scope-analysis` first; an unfamiliar table goes to `explore-data`; when Claude keeps getting tables or metrics wrong, set up `data-context`.

## 2. Default path (lookups and general analyses)

1. **Size the ask**: quick answer, full analysis, or formal report. State the interpretation if the question is ambiguous and answer it; stop to ask only when the ambiguity would change the answer.
2. **Get the data**: with a `~~data warehouse` connector (see [CONNECTORS.md](../../CONNECTORS.md)), find tables, write the query with `sql`, and run it. Without one, ask for pasted results or a file, or write the query for the user to run. Prefer agreed definitions (DATA_CONTEXT.md, semantic layer) over re-deriving metrics.
3. **Analyze**: compute, compare to something (prior period, target, normal range), and break complex questions into sub-questions.
4. **Validate before presenting**: row counts, unexpected nulls, magnitude, gaps in time series, subtotals summing to totals, join fan-out. Anything off becomes a caveat or a fix.
5. **Present** in the answer format below; add a chart via `visualization` only when it beats a table.

Full workflow and examples: `references/analysis-workflow.md`.

## 3. Answer format (every answer that contains a number)

1. **Answer first**: one line with the answer and its key number.
2. **Definition**: metric, filters, period, time zone.
3. **Receipt**: the SQL or calculation behind each number, in a short code block. Never present a number that was not computed or read from a named source.
4. **Confidence**: High / Medium / Low, with the reason.
5. **Caveats**: at most 2, only ones that could change the decision.
6. **Next step**: optional, one line.

Habits (state the grain, separate facts from estimates and hypotheses, round in prose but not in tables, say "the data can't answer this" when true): `references/answer-format.md`.

## 4. Quick intents

| User says | Chain |
|---|---|
| "check my data" | `explore-data` → `data-quality-audit` → verdict (usable / with caveats / not usable) |
| "why did X move" | `metric-movement-explainer` |
| "plan an experiment" | `experiments` (design mode) |
| "review this SQL" | `sql` (review and tie-out steps) |
| "set up data context" | `data-context` (file mode) |
| "triage this request" | `scope-analysis` (triage mode) |
| "weekly report" | `recurring-report`, drivers from `metric-movement-explainer` |
| "exec summary" | `data-storytelling` → `analysis-qa` on every number |

Step-by-step versions: `references/quick-intents.md`.

## 5. Stage map

- **0 Entry**: `analyst`
- **1 Scope and context**: `scope-analysis`, `data-context`
- **2 Data and SQL**: `explore-data`, `data-quality-audit`, `sql`, `data-definitions`
- **3 Analysis**: `cohort-analysis`, `funnel-analysis`, `segmentation-analysis`, `time-series-analysis`, `metric-reconciliation`, `experiments`, `metric-movement-explainer`, `business-metrics`, `statistical-analysis`
- **4 Present**: `visualization`, `dashboard`, `data-storytelling`, `recurring-report`
- **5 Control**: `analysis-qa`, `explain-methodology`, `impact-quantification`, `analysis-documentation`; agent `analysis-reviewer`

## 6. Teaching layer

Only when the user says learn, teach, explain, practice, or quiz (otherwise answer normally):
1. Identify the method and load the specialist skill's SKILL.md and its reference files.
2. Teach in this order: the question the method answers, the steps with the why behind each, the traps, then a worked example with toy numbers.
3. Practice: 2-3 practice questions, one at a time. Grade each answer with the rubric in `references/learn-mode-playbook.md` (structure, definitions, sanity checks, trade-offs, communication) and show a strong answer.
4. Offer the next topic on the study path in the playbook. If the user asks for a mock interview, keep the interviewer role: ask, wait, probe, then debrief.

## Learn mode

Only when the user asks to learn or practice this method ("learn", "teach me", "explain", "practice", "quiz me"); otherwise just do the work:
1. Explain the reasoning behind each step of the workflow above: why it exists and what goes wrong without it. Draw on this skill's reference files.
2. Walk through a small worked example with concrete numbers (invent a toy dataset if none is given, and say it is invented).
3. Ask 2-3 practice questions one at a time (case-style if the user is preparing for interviews); critique each answer against the workflow and the common traps, then show what a strong answer looks like.

Worked-example seed: a stakeholder asks "how many users signed up last week?": classify it, write the query, and answer in the six-part format from a 3-row toy table.
