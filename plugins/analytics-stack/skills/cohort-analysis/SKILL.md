---
name: cohort-analysis
description: "Builds cohort retention analyses: defines the cohort and the retention event, produces a cohort x period retention matrix, heatmap, and curves, and interprets where users drop off and whether newer cohorts retain better. Includes cohort SQL patterns with a guard against immature periods. Use for \"is retention improving?\", N-day, weekly, or monthly retention curves, comparing cohorts by channel, plan, or signup period, finding when users churn, or retention inputs for LTV. Not for step-by-step conversion within a journey (funnel-analysis) or churn and NRR as board metrics (business-metrics)."
---

# Cohort Analysis

> **Paths and outputs:** `scripts/`, `references/` and `assets/` paths in this skill are relative to this skill's own folder (the base directory shown when the skill loads), not to the working directory. Run scripts by their full path, e.g. `python3 "<skill-folder>/scripts/<script>.py" ...`, from any directory. Write generated files (CSVs, charts, reports) to `analysis-output/` in the working directory (create it if missing), never inside the plugin folder. Python packages: see the plugin's `requirements.txt`.

Aggregate retention hides everything. Cohorts show whether newer users behave better or worse, and when they leave.

## When to use
- "Is retention improving?" for a product, feature, or plan
- N-day, weekly, or monthly retention curves
- Comparing cohorts by acquisition channel, plan, geography, or signup period
- Finding the period where users typically churn
- Inputs for LTV or payback calculations

## Process
1. **Define cohort and activity**: cohort grouping (signup month, first purchase week) and what counts as retained (login, purchase, key action). Write both in the report header. "Active" is a decision, not a given.
2. **Get the data**: adapt `scripts/cohort_query.sql` (set `cohort_date` and `activity_date`) to produce `user_id, cohort_date, activity_date`. For retention computed in the warehouse, use `references/cohort-sql-patterns.md`.
3. **Build cohorts**: `scripts/cohort_builder.py --input events.csv --granularity monthly --output cohort_table.csv`.
4. **Retention matrix**: `scripts/retention_matrix.py --input cohort_table.csv --output retention.csv` gives cohort × period retention rates.
5. **Visualize**: `scripts/cohort_visualizer.py --input retention.csv --output heatmap.png` (add `--chart curves` for retention curves). Requires matplotlib and seaborn.
6. **Interpret**: compare curves at the same age (e.g. month-3 retention by cohort), look for where curves flatten (the retained core), and flag cohorts that are too young or too small. See `references/retention_metrics_glossary.md` and `references/cohort_definition_patterns.md`.
7. **Report**: `assets/cohort_report_template.md` and/or `assets/retention_matrix.html` heatmap.

## Inputs the skill needs
- Required: events with `user_id`, cohort date, activity date
- Required: granularity and retention-event definition
- Optional: minimum cohort size (≥ 100 recommended), periods to track, segment attributes

## Output
- Retention matrix CSV, heatmap, and curves
- Report: definitions, key retention numbers, cohort comparison, where users drop, implications

## Common traps
- Comparing recent cohorts with incomplete periods (the right-hand triangle) to mature ones
- Sizing cohorts from active users only, so never-active signups drop out of the denominator (the bundled `scripts/cohort_query.sql` emits a period-0 row per member to prevent this)
- Small cohorts producing noisy rates that look like trends
- Mixing "retained in period N" (classic) with "active in N or later" (rolling) definitions
- Calendar-period retention (December cohort) confounded with seasonality

## Learn mode

Only when the user asks to learn or practice this method ("learn", "teach me", "explain", "practice", "quiz me"); otherwise just do the work:
1. Explain the reasoning behind each step of the workflow above: why it exists and what goes wrong without it. Draw on this skill's reference files.
2. Walk through a small worked example with concrete numbers (invent a toy dataset if none is given, and say it is invented).
3. Ask 2-3 practice questions one at a time (case-style if the user is preparing for interviews); critique each answer against the workflow and the common traps, then show what a strong answer looks like.

Worked-example seed: three monthly cohorts of 100, 80, and 50 users: build the retention matrix and point out the immature cells.
