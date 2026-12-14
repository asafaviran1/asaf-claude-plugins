# Quick intents

> Adapted from the eight workflow commands in nimrodfisher/data-analytics-skills (`commands/`, MIT); modified to route to analytics-stack skills.

Each intent is a short chain of skills. Run the steps in order and reply in the answer format (`answer-format.md`).

## Check my data
Input: a file path or table name.
1. `explore-data`: overview, grain check, nulls, outliers, distributions.
2. If the data feeds reporting or has keys and relationships, continue with `data-quality-audit`: duplicates, referential integrity, business rules, freshness.
3. Reply with the verdict first (usable / usable with caveats / not usable), then the top issues by severity, each with its fix.
4. If no DATA_CONTEXT.md exists, offer to start one with `data-context` and add any gotchas found.

## Why did it move
Input: a metric and period, e.g. "conversion dropped last week".
1. `metric-movement-explainer`: pin the exact definition, filters, and comparison period. Ask only if DATA_CONTEXT.md and the conversation don't settle it.
2. Check whether the change is outside normal variance, then rule out data issues (freshness, partial period, tracking or definition changes).
3. Decompose with its `metric_decomposition.py` script (rate or total mode) and drill one level into the top contributor.
4. Match the timing to known events and test each hypothesis.
5. Reply with the headline first: the driver's share of the change, rejected hypotheses, data checks passed, confidence, next step.

## Plan an experiment
Input: what is being tested and the metric it should move.
1. `experiments`, design mode: hypothesis, one primary metric, 2-4 guardrails.
2. Get the baseline and daily traffic (ask if unknown), then run its `sample_size_calculator.py`. With a fixed deadline, use `--days` to show the detectable effect.
3. Feasibility verdict: run as designed, redesign, or don't A/B test.
4. Fill its experiment plan template, including decision rules and the QA checklist.

## Review SQL
Input: a query, a .sql path, or "the last query".
1. `sql`, review steps: state what the query should calculate and its output grain.
2. Run its `sql_lint.py` with the right `--dialect`.
3. Walk its trap checklist and run the grain and fan-out tie-out queries if a database is connected.
4. Return findings by severity (correctness first), each with a fix, then the corrected, commented query.

## Set up data context
Input: data files, a schema export, or a warehouse to profile.
1. `data-context`, file mode: scaffold with `context_scaffold.py` (data files or `--schema-csv`), or profile the warehouse directly if connected.
2. Ask the interview questions, gotchas and metric definitions first, about five at a time.
3. Write DATA_CONTEXT.md (under ~300 lines) and add `See @DATA_CONTEXT.md for data rules` to CLAUDE.md.
4. Validate with 2-3 known-answer questions; add a gotcha for anything that came out wrong.

## Triage a request
Input: the request as received.
1. `scope-analysis`, triage mode: classify (lookup, recurring, diagnostic, decision, exploration, validation) and score priority.
2. Draft the reply from its reply templates: clarifying questions, quick answer, scope proposal, redirect, or deferral.
3. For a lookup with data available, answer directly with definition, source, and freshness.
4. For bigger asks, draft the analysis brief and switch to plan mode.

## Weekly report
Input: a daily metrics file or query, and week or month.
1. `recurring-report`: run its `period_comparison.py` on the daily data (complete periods only).
2. For each flagged metric, find the driver with `metric-movement-explainer`; say "within normal range" for the rest.
3. Write the headline last: one sentence with a number, bad news first.
4. Assemble with its weekly report template, then offer to automate it.

## Executive summary
Input: the audience (e.g. "for the CFO"), using findings from the conversation or a file.
1. `data-storytelling`, stage 1: rank findings into the top 3-5 insights with impact and confidence.
2. `data-storytelling`, stage 3: write it answer-first for the audience: situation, insights with numbers, recommendations with owners, decision needed.
3. `analysis-qa`, self-QA mode, on every number in the draft before showing it.
4. Return the summary plus one line listing any number that could not be verified.
