---
name: sql
description: "Writes, reviews, and ties out SQL across dialects (PostgreSQL, Snowflake, BigQuery, Redshift, Databricks, MySQL, SQL Server, DuckDB). Writes readable CTE-based queries with the grain stated, then lints and reviews them for queries that run but return wrong numbers (join fan-out, wrong grain, LEFT JOIN filters, wrong date column, NULL and integer-division traps, average of ratios), proves the grain, ties one number to a trusted source, and checks cost and partition pruning. Use for translating a data need into SQL, optimizing a slow or expensive query, porting between dialects, reviewing AI-written or teammate SQL, a result that \"looks off\", or practicing SQL. Not for explaining a query to non-technical readers (explain-methodology) or finding why two sources disagree (metric-reconciliation)."
---

# SQL

> **Paths and outputs:** `scripts/`, `references/` and `assets/` paths in this skill are relative to this skill's own folder (the base directory shown when the skill loads), not to the working directory. Run scripts by their full path, e.g. `python3 "<skill-folder>/scripts/<script>.py" ...`, from any directory. Write generated files (CSVs, charts, reports) to `analysis-output/` in the working directory (create it if missing), never inside the plugin folder. Python packages: see the plugin's `requirements.txt`.

Write it, then try to break it. The most dangerous SQL bug doesn't error: it returns a plausible, wrong number.

## When to use
- Turning a natural-language data need into a query
- Reviewing SQL written by an AI assistant or a teammate before it feeds a decision
- A result "looks off" or doesn't match another source
- A query is slow, expensive, or must move to another engine

## Process

**Write**
1. **Pin intent and grain**: output columns, filters, aggregations, joins, ordering, limits, and what one output row represents. If the grain can't be stated, clarify first.
2. **Dialect**: ask once if unknown and remember it. Syntax, date functions, and performance features per engine: `references/sql-patterns-and-dialects.md` (also window functions, dedup, cohort and funnel patterns).
3. **Discover schema** with `~~data warehouse` tools if connected: relevant tables, types, partition or clustering keys, existing views. Check DATA_CONTEXT.md for definitions and gotchas.
4. **Write**: one CTE per logical step with descriptive names, filters pushed early, partition filters, no `SELECT *`, the right join type, a comment for each non-obvious rule, and the grain in a header comment. Detail: `references/query-writing-workflow.md`.

**Review** (always for anything that feeds a number someone acts on)
5. **Lint**: `scripts/sql_lint.py --input query.sql --dialect snowflake` (or `--sql "<query>"`, `--json` for machine output). Fix every ERROR, verify every WARN.
6. **Walk the traps**: `references/ai_sql_traps.md` (grain, joins, filters and time, aggregation math, hidden rows); fixes in `references/sql_anti_patterns.md`.
7. **Prove the grain**: duplicate-key check, COUNT(*) vs COUNT(DISTINCT key) after each join, rows lost by inner joins (section 6 of the traps file). For large tables, estimate join blow-up with `scripts/cardinality_estimator.py`.

**Tie out and tune**
8. **Tie out one number** against an independent trusted source; explain any gap above 1-2% (bigger conflicts: `metric-reconciliation`).
9. **Cost and performance**: `scripts/explain_plan_parser.py --input plan.txt --engine snowflake`; pruning and engine quirks in `references/engine_specific_guide.md`.
10. **Present**: the full query, a line per CTE, performance notes, and variations (time range, granularity). For reviews, fill `assets/query_review_template.md` (correctness, then performance, then style, each with severity and fix) plus `assets/optimization_recommendations.md` if needed. Offer to run it if a warehouse is connected.

Repo review procedure: `references/review-procedure.md`.

## Inputs the skill needs
- Required: the data need or the SQL text; the target engine
- Optional: business definition of the metric, schemas and row counts, EXPLAIN output, a trusted number to tie out against

## Output
- Commented query with the grain stated at the top
- For reviews: findings by severity (correctness first) with corrected SQL, grain and tie-out results, performance recommendations

## Common traps
- Approving a query because it runs and the number "looks reasonable"
- `SELECT DISTINCT` to "fix" duplicates, which hides fan-out instead of fixing the join
- Logic checked, definition not (gross vs. net, which date column, which statuses)
- Reviewing only the final SELECT; most bugs live in CTEs and joins
- Presence-only funnels (`MAX(CASE ...)` per event) that ignore step order; use the ordered pattern in `funnel-analysis`

## Learn mode

Only when the user asks to learn or practice this method ("learn", "teach me", "explain", "practice", "quiz me"); otherwise just do the work:
1. Explain the reasoning behind each step of the workflow above: why it exists and what goes wrong without it. Draw on this skill's reference files.
2. Walk through a small worked example with concrete numbers (invent a toy dataset if none is given, and say it is invented).
3. Ask 2-3 practice questions one at a time (case-style if the user is preparing for interviews); critique each answer against the workflow and the common traps, then show what a strong answer looks like.

Worked-example seed: orders (3 rows) joined to order_items (2 items per order): show revenue doubling from fan-out, then fix it by aggregating items before the join.
