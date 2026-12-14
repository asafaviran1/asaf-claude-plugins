---
name: explore-data
description: "Profiles an unfamiliar table or file to learn its shape before any analysis: grain and key uniqueness, column types, null rates, distributions, outliers, sentinel values, correlations, and candidate joins, then recommends the dimensions, metrics, and follow-up analyses worth running. Works on a live warehouse table or a CSV/Parquet/Excel/JSON file. Use for \"what's in this data?\", \"profile this dataset\", \"is this usable?\", a new file or table, surprising numbers that need a look at the raw data, or before modeling or statistical tests. Not for a formal, scored quality audit of a production pipeline (data-quality-audit) or for checking a finished analysis (analysis-qa)."
---

# Explore Data

> **Paths and outputs:** `scripts/`, `references/` and `assets/` paths in this skill are relative to this skill's own folder (the base directory shown when the skill loads), not to the working directory. Run scripts by their full path, e.g. `python3 "<skill-folder>/scripts/<script>.py" ...`, from any directory. Write generated files (CSVs, charts, reports) to `analysis-output/` in the working directory (create it if missing), never inside the plugin folder. Python packages: see the plugin's `requirements.txt`.

Understand the data before trusting any number from it. Follow with `data-quality-audit` when the data feeds production reporting.

## When to use
- A new dataset or table arrives
- An analysis produced surprising numbers and the raw data needs checking
- Someone asks "what's in this table?" or "is this reliable?"
- Before a model or test that assumes clean inputs

## Process
1. **Access**: with a `~~data warehouse` connector, resolve the table and run profiling queries (schema-exploration SQL in `references/profiling-guide.md`). With a file, load it. With neither, ask for one or give the user profiling queries to run.
2. **Grain and structure**: rows, columns, date range, freshness. State what one row represents and prove the candidate key is unique. Classify each column: identifier, dimension, metric, temporal, text, boolean, structural. Quick file overview: `scripts/data_overview.py --input data.csv`.
3. **Nulls**: `scripts/null_profiler.py --input data.csv`; thresholds in `references/quality_thresholds.md` (warn >5%, alert >20% unless the business context says otherwise). Separate "missing" from "not applicable".
4. **Distributions and sentinels**: `scripts/distribution_summary.py --input data.csv`. Look for impossible values (negative ages, future dates), placeholder spikes (0, -1, 999999, 1970-01-01, "N/A", "test"), and cardinality surprises (a `user_id` with 50 distinct values).
5. **Outliers**: `scripts/outlier_detector.py --input data.csv --method iqr`. For each, decide: real signal, unit error (cents vs. dollars), test data, or pipeline bug. Never drop without knowing why.
6. **Relationships**: `scripts/correlation_explorer.py --input data.csv --threshold 0.8` flags redundancy or leakage. Note foreign-key candidates, hierarchies (country > state > city), and derived columns.
7. **Recommend**: best slicing dimensions (3-50 values), key metrics, time columns, join keys, and 3-5 concrete follow-up analyses.
8. **Sign off and write up**: walk `references/eda_checklist.md`. Present the profile in the "Data Profile" format from `references/profiling-guide.md`; for a fuller record use `assets/eda_report_template.md` and `assets/findings_summary.md` (top 3-5 issues with severity and fix). Large files or polars: `references/pandas_polars_recipes.md`.

Repo procedure with the original script flow: `references/eda-procedure.md`.

## Inputs the skill needs
- Required: table name or file (CSV / Parquet / Excel / JSON)
- Required: what one row should represent (business grain), if known
- Optional: threshold overrides, columns to skip (PII, blobs, high-cardinality IDs)

## Output
- Data profile: overview, column details by type, quality issues with severity, recommended explorations
- Findings summary with fixes; optional full EDA report

## Common traps
- Skipping the grain check, which leads to wrong denominators and join fan-out later
- Treating sentinel values as real data
- Dropping outliers without finding out why they exist
- Profiling a sample and reporting it as the full population

## Learn mode

Only when the user asks to learn or practice this method ("learn", "teach me", "explain", "practice", "quiz me"); otherwise just do the work:
1. Explain the reasoning behind each step of the workflow above: why it exists and what goes wrong without it. Draw on this skill's reference files.
2. Walk through a small worked example with concrete numbers (invent a toy dataset if none is given, and say it is invented).
3. Ask 2-3 practice questions one at a time (case-style if the user is preparing for interviews); critique each answer against the workflow and the common traps, then show what a strong answer looks like.

Worked-example seed: a 10-row orders table with one duplicated order_id, a -1 amount, and a 1970-01-01 date: find all three and say what each would break.
