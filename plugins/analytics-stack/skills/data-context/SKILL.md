---
name: data-context
description: "Captures the company-specific rules Claude needs to query data correctly, in one of two forms. File mode scaffolds a lean DATA_CONTEXT.md (grain, keys, joins, metric definitions, gotchas, trusted numbers) from data files or a schema export and wires it into CLAUDE.md. Company-skill mode interviews analysts and discovers the warehouse schema to generate, or extend, a packaged company data-analysis skill with entity, metric, and per-domain table references. Use when starting on a new warehouse or dataset, when Claude keeps picking the wrong table, date column, or metric, or for \"set up data context\", \"create a data skill for our warehouse\", \"add context about [domain]\". Not for documenting one table's columns or a metric's YAML (data-definitions) or for profiling a dataset (explore-data)."
---

# Data Context

> **Paths and outputs:** `scripts/`, `references/` and `assets/` paths in this skill are relative to this skill's own folder (the base directory shown when the skill loads), not to the working directory. Run scripts by their full path, e.g. `python3 "<skill-folder>/scripts/<script>.py" ...`, from any directory. Write generated files (CSVs, charts, reports) to `analysis-output/` in the working directory (create it if missing), never inside the plugin folder. Python packages: see the plugin's `requirements.txt`.

AI gets numbers wrong mostly because it doesn't know the house rules: amounts in cents, test accounts in `orders`, revenue by `completed_at` in UTC. Write them down once.

## When to use
- Starting analysis on a new warehouse, database, or dataset
- Claude keeps choosing the wrong table, date column, or metric definition
- Onboarding a teammate (human or AI) onto the data
- A number turned out wrong: capture the lesson as a gotcha

## Choose the mode
- **File mode** (default): one project or a handful of tables; a single `DATA_CONTEXT.md` read every session.
- **Company-skill mode**: a whole warehouse, several domains, or context to share across a team as an installable skill.

## Process

**Shared interview** (both modes). Ask conversationally, a few at a time, in this priority order: gotchas; what "user" or "customer" means and which IDs link entities; the 2-3 most-asked metrics and their exact formulas; what must always be filtered out (test, internal, fraud, deleted); grain of the key tables; trusted numbers for tie-out. Question bank: `references/what_to_capture.md`.

**File mode**
1. **Scaffold**: `scripts/context_scaffold.py --files t1.csv t2.parquet --output DATA_CONTEXT.md`, or `--schema-csv` with an `INFORMATION_SCHEMA.COLUMNS` export. With a live `~~data warehouse` connection, run profiling queries and fill `assets/context_package_template.md` directly.
2. **Fill the human-only parts** from the interview. Link an existing semantic layer instead of redefining metrics (`data-definitions`).
3. **Keep it lean**: under ~300 lines; check with `scripts/token_counter.py --input DATA_CONTEXT.md`.
4. **Wire it in**: add `See @DATA_CONTEXT.md for data rules` to CLAUDE.md (or upload as project knowledge).
5. **Validate**: ask 3 known-answer questions, score with `references/context_quality_rubric.md`; each miss becomes a gotcha.
6. **One-off sessions**: bundle task, schema, and findings with `scripts/context_bundler.py` per `references/context_layering_guide.md`.

**Company-skill mode** (see `references/company-skill-playbook.md`)
1. **Discover**: identify the dialect and use `~~data warehouse` schema tools to list schemas and pull the 3-5 most-queried tables.
2. **Interview** as above, then generate `[company]-data-analyst/` from `references/skill-template.md`, one file per domain from `references/domain-template.md`, and dialect notes from `references/sql-dialects.md`. Compare with `references/example-output.md`.
3. **Check** against the quality checklist in the playbook (entity disambiguation, standard filters, 2-3 sample queries per domain, correct dialect).
4. **Package**: `python scripts/package_data_skill.py <skill-folder> [output-dir]` produces a `.skill` zip.
5. **Iterate**: for "add context about [domain]", load the existing skill, find the gap, add `references/[domain].md`, update its navigation section, and repackage.

## Inputs the skill needs
- Required: table samples or a schema export, or warehouse access
- Required: a data owner or SME for business rules
- Optional: existing docs, dbt project, semantic layer, published numbers for tie-out

## Output
- File mode: `DATA_CONTEXT.md` plus the CLAUDE.md line and known-answer validation results
- Company-skill mode: a packaged company data-analysis skill with entity, metric, and domain references

## Common traps
- Dumping the full schema; Claude can read the schema, what it lacks is the rules
- Definitions copied from dbt that then drift; link, don't copy
- Never updating it: add a gotcha every time a number is wrong
- Credentials or connection strings in the file

## Learn mode

Only when the user asks to learn or practice this method ("learn", "teach me", "explain", "practice", "quiz me"); otherwise just do the work:
1. Explain the reasoning behind each step of the workflow above: why it exists and what goes wrong without it. Draw on this skill's reference files.
2. Walk through a small worked example with concrete numbers (invent a toy dataset if none is given, and say it is invented).
3. Ask 2-3 practice questions one at a time (case-style if the user is preparing for interviews); critique each answer against the workflow and the common traps, then show what a strong answer looks like.

Worked-example seed: a 3-table schema (users, orders, events) where amounts are in cents and test accounts have is_test = true: write the gotchas and one metric definition.
