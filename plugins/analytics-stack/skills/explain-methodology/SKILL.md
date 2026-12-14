---
name: explain-methodology
description: "Explains how a result was produced, either the analysis method or the SQL behind a number, in plain language calibrated to the audience, with honest limitations. Use for \"how did you get that?\", \"what does this query actually calculate?\", writing a methodology section, or documenting a query or dbt model for non-technical readers. Not for checking whether SQL is correct (sql) or for writing the findings story (data-storytelling)."
---

# Explain Methodology

> **Paths and outputs:** `scripts/`, `references/` and `assets/` paths in this skill are relative to this skill's own folder (the base directory shown when the skill loads), not to the working directory. Run scripts by their full path, e.g. `python3 "<skill-folder>/scripts/<script>.py" ...`, from any directory. Write generated files (CSVs, charts, reports) to `analysis-output/` in the working directory (create it if missing), never inside the plugin folder. Python packages: see the plugin's `requirements.txt`.

Builds trust by showing the work. Two inputs, same goal:
- **A method** (A/B test, attribution, forecast, model) → plain-language methodology write-up
- **A SQL query** → step-by-step business logic plus validation questions

## When to use
- Delivering findings where the audience must trust the method
- A stakeholder asks what a query or metric actually calculates
- Documenting a query library or dbt model for non-technical readers
- Checking that a query's logic matches the business requirement
- Onboarding analysts onto legacy, undocumented SQL

## Process
1. **Pick the audience tier**: executive (why/what), business (what/how), or technical peer (full detail). See `references/audience_depth_guide.md`.
2. **If explaining SQL, translate it clause by clause**: run `scripts/sql_explainer.py` for a first-pass parse. Then describe in plain words:
   - FROM/JOIN: which sources are combined and what the join keeps. Flag join types that don't fit the purpose.
   - WHERE: each filter as a business rule (`status = 'completed'` → "paid and fulfilled orders only").
   - GROUP BY/aggregates: what is computed and at what grain.
   - Output columns: business meaning and edge cases (nulls, units, rounding).
   See `references/sql_pattern_library.md`.
3. **If explaining a method**, pick a pattern (narrative, layered summary + appendix, or Q&A) from `references/methodology_explanation_patterns.md`. Cover the question, data, method, assumptions, and key limitation.
4. **Rewrite in plain language**: swap statistical terms for business equivalents using the translation table in `references/methodology_explanation_patterns.md`.
5. **State limitations honestly**: at least one real limitation and what it means for the conclusion. For SQL, list issues (null propagation, fan-out, hardcoded dates) and 3–5 questions for the query author.
6. **Produce the deliverable**: `assets/methodology_writeup_template.md`, `assets/methodology_slide_template.md` (if presenting), or `assets/query_documentation_template.md` (for SQL).

## Inputs the skill needs
- Required: the method description or the full SQL query
- Required: audience type
- Optional: business question, table/column meanings, known assumptions or limitations

## Output
- Plain-language methodology write-up or slide, with a limitations section
- Query documentation: purpose, step-by-step logic, output columns, business rules, validation questions

## Common traps
- Explaining every step in equal detail. Lead with the one decision that most affects the result.
- Omitting limitations to look confident. It backfires when the first question hits.
- For an actual correctness review of SQL, use `sql`

## Learn mode

Only when the user asks to learn or practice this method ("learn", "teach me", "explain", "practice", "quiz me"); otherwise just do the work:
1. Explain the reasoning behind each step of the workflow above: why it exists and what goes wrong without it. Draw on this skill's reference files.
2. Walk through a small worked example with concrete numbers (invent a toy dataset if none is given, and say it is invented).
3. Ask 2-3 practice questions one at a time (case-style if the user is preparing for interviews); critique each answer against the workflow and the common traps, then show what a strong answer looks like.

Worked-example seed: a 15-line SQL query whose WHERE clause filters the right-hand table of a LEFT JOIN: explain it in plain language and flag the filter that turns it into an inner join.
