---
name: metric-reconciliation
description: "Finds out why two sources disagree on the same metric: pins both definitions, computes the gap, bisects both computation paths to the divergence point, classifies the root cause, and documents the resolution and canonical definition. Use when two dashboards, reports, or teams show different numbers for the same KPI, when finance and product numbers don't match, after a pipeline migration, or when a stakeholder asks \"which number is right?\". Not for a metric that changed over time (metric-movement-explainer) or for reviewing a single query (sql)."
---

# Metric Reconciliation

> **Paths and outputs:** `scripts/`, `references/` and `assets/` paths in this skill are relative to this skill's own folder (the base directory shown when the skill loads), not to the working directory. Run scripts by their full path, e.g. `python3 "<skill-folder>/scripts/<script>.py" ...`, from any directory. Write generated files (CSVs, charts, reports) to `analysis-output/` in the working directory (create it if missing), never inside the plugin folder. Python packages: see the plugin's `requirements.txt`.

"Why does the dashboard say $1.24M and finance says $1.18M?" Almost always the cause is a definition, timing, or join difference, not a mystery. Trace it step by step.

## When to use
- Two dashboards or reports show different values for the same KPI
- Finance vs. product vs. marketing numbers don't match
- Validating a new data model or pipeline against the legacy one
- A metric shifted after a pipeline or schema change
- Deprecating a reporting source and proving the replacement matches

## Process
1. **Pin both definitions**: numerator, denominator, filters, date column, time zone, currency, and refresh time for each source. Definition mismatch is the most common cause.
2. **Pull same-period values**: from each source, with row counts and the query or calculation path.
3. **Compute the gap**: `scripts/reconcile_metrics.py --values A B --metric <name> --tolerance 0.01`, or `--source-a/--source-b` with CSVs. Within the agreed tolerance (see `references/reconciliation_patterns.md`), document it and close.
4. **Bisect the computation path**: compare the two paths stage by stage (raw rows → filters → joins → dedup → aggregation) until the numbers diverge. Usual suspects: join type, filter order, null handling, date truncation and time zone, dedup logic, late-arriving data, FX rates.
5. **Classify the root cause**: definition mismatch, timing/freshness, grain/aggregation, or a bug. Quote the diverging code. Use the patterns in `references/reconciliation_patterns.md`.
6. **Resolve and document**: fix the bug or declare the canonical source and definition, then fill `assets/reconciliation_report_template.md`. Feed the agreed definition into `data-definitions` and add a gotcha to the data context.

## Inputs the skill needs
- Required: metric name and each source's definition or query
- Required: the period showing the discrepancy and both values
- Optional: row-level extracts for line-by-line diff, recent pipeline/schema changes

## Output
- Reconciliation report: source A vs. B, gap, divergence point, root cause, resolution
- Corrected query or pipeline fix (if a bug)
- Agreed tolerance and canonical definition

## Common traps
- Comparing totals refreshed at different times
- Reconciling the aggregate only. Diffing at row level finds the cause faster.
- "Fixing" the gap with a plug instead of finding the divergence
- Declaring a winner without updating the definition everywhere it is used

## Learn mode

Only when the user asks to learn or practice this method ("learn", "teach me", "explain", "practice", "quiz me"); otherwise just do the work:
1. Explain the reasoning behind each step of the workflow above: why it exists and what goes wrong without it. Draw on this skill's reference files.
2. Walk through a small worked example with concrete numbers (invent a toy dataset if none is given, and say it is invented).
3. Ask 2-3 practice questions one at a time (case-style if the user is preparing for interviews); critique each answer against the workflow and the common traps, then show what a strong answer looks like.

Worked-example seed: dashboard revenue $1.24M vs. finance $1.18M: trace the gap to refunds and a UTC vs. local-time date cut-off.
