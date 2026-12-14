---
name: data-quality-audit
description: "Runs a formal, scored data quality audit of a table or pipeline load covering completeness, duplicates, referential integrity, business-rule validity, and freshness, with severity ratings, a shareable HTML report, and checks to automate. Use when validating a pipeline load, onboarding a new data source, investigating \"wrong totals\" or stale-data complaints, or producing a data quality scorecard for governance. Not for a first exploratory look at an unfamiliar dataset (explore-data) or for QA of a finished analysis (analysis-qa)."
---

# Data Quality Audit

> **Paths and outputs:** `scripts/`, `references/` and `assets/` paths in this skill are relative to this skill's own folder (the base directory shown when the skill loads), not to the working directory. Run scripts by their full path, e.g. `python3 "<skill-folder>/scripts/<script>.py" ...`, from any directory. Write generated files (CSVs, charts, reports) to `analysis-output/` in the working directory (create it if missing), never inside the plugin folder. Python packages: see the plugin's `requirements.txt`.

Answers "can we trust this data for reporting?" with scored, evidence-backed checks. For a first look at an unfamiliar dataset, start with `explore-data`.

## When to use
- New data was loaded and must be validated before reports consume it
- A stakeholder flagged wrong totals, unexpected nulls, or stale numbers
- Onboarding a new source before building on it
- A governance process needs a formal quality scorecard

## Process
1. **Completeness**: `scripts/null_counter.py` for a per-column null profile against thresholds for the business context.
2. **Duplicates**: `scripts/duplicate_finder.py` for full-row and key-level duplicates. Decide whether they are intentional (versioning, SCD) or errors (pipeline fan-out, retries).
3. **Referential integrity**: `scripts/referential_integrity.py` for the orphan rate per foreign-key relationship. Orphans silently disappear in inner joins.
4. **Validity**: `scripts/value_range_validator.py` against business rules (ranges, allowed values, formats) from `references/business_rule_patterns.md`.
5. **Freshness**: `scripts/freshness_check.py` compares the latest timestamp to the expected lag or SLA. Also check that the latest period is complete.
6. **Score**: map each finding to a dimension in `references/quality_dimensions.md` and rate it CRITICAL / HIGH / MEDIUM / LOW by downstream impact (which reports and decisions break).
7. **Report**: `assets/audit_report_template.html` (shareable) and `assets/quality_rubric.md` (one-page scorecard). Add recurring checks as dbt tests or pipeline assertions.

## Inputs the skill needs
- Required: dataset or table(s)
- Required: keys and relationships (PKs, FKs)
- Required: business rules (valid ranges, value sets, freshness SLA)
- Optional: severity thresholds, pipeline schedule, list of downstream consumers

## Output
- HTML audit report and one-page quality scorecard
- Per-check pass/fail with counts and examples of failing rows
- Recommended fixes and checks to automate

## Common traps
- Reporting null counts without saying which reports they break
- Calling expected duplicates (history tables) errors, or the reverse
- Checking freshness of the max timestamp but not completeness of the latest day
- A one-off audit with no automated test added afterward

## Learn mode

Only when the user asks to learn or practice this method ("learn", "teach me", "explain", "practice", "quiz me"); otherwise just do the work:
1. Explain the reasoning behind each step of the workflow above: why it exists and what goes wrong without it. Draw on this skill's reference files.
2. Walk through a small worked example with concrete numbers (invent a toy dataset if none is given, and say it is invented).
3. Ask 2-3 practice questions one at a time (case-style if the user is preparing for interviews); critique each answer against the workflow and the common traps, then show what a strong answer looks like.

Worked-example seed: orders (8 rows) and customers (5 rows) with one orphan customer_id and a latest timestamp 30 hours old against a 24-hour SLA: score both findings.
