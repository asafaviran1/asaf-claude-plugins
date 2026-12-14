# analytics-stack

One analytics workflow, from a vague question to a signed-off answer, for Claude. It merges two skill sets into 24 non-overlapping skills behind a single entry point, `analyst`, and adds a **Learn mode** to every skill, so the same stack is used for real work and for learning and practicing the methods.

- Anthropic's **Data** plugin (Apache-2.0): SQL dialect knowledge, data profiling, HTML dashboards, chart code, validation pitfalls, company data-skill generator, warehouse connectors.
- **nimrodfisher/data-analytics-skills** (MIT): step-by-step procedures, calculators (SRM, sample size, MDE, mix vs. rate, LTV/CAC/NRR), templates, and a reviewer agent.

## What's inside, by stage

| Stage | Skill | What it does | Source |
|---|---|---|---|
| 0 Entry | `analyst` | Classifies the question, routes it, answers lookups; answer-first format; quick intents; Learn mode (teaching and practice) | New. Data `analyze` workflow + repo analyst output style and 8 commands |
| 1 Scope and context | `scope-analysis` | Triage a request, ask the five questions, plan sub-questions, effort, risks | Repo `request-triage` + `analysis-planning` |
| | `data-context` | DATA_CONTEXT.md for a project, or a packaged company data skill | Repo `data-context-setup` + Data `data-context-extractor` |
| 2 Data and SQL | `explore-data` | Profile a new table or file: grain, nulls, distributions, outliers, relationships | Data `explore-data` + repo `programmatic-eda` |
| | `data-quality-audit` | Scored audit: completeness, duplicates, referential integrity, rules, freshness | Repo |
| | `sql` | Write, lint and review, prove the grain, tie out, tune; dialect reference | Data `write-query` + `sql-queries` + repo `sql-review` |
| | `data-definitions` | Data dictionary, schema mapping, semantic-layer metric YAML | Repo `data-dictionary` + `semantic-model-builder` |
| 3 Analysis | `cohort-analysis` | Retention matrix, curves, cohort comparison; cohort SQL patterns | Repo + Data cohort SQL |
| | `funnel-analysis` | Ordered funnels, drop-off, time to convert; corrected ordered funnel SQL | Repo + new SQL reference |
| | `segmentation-analysis` | Rule-based, RFM, or clustering segments tied to a decision | Repo |
| | `time-series-analysis` | Trend vs. seasonality, anomalies, backtested forecasts | Repo |
| | `metric-reconciliation` | Why two sources disagree on the same metric | Repo |
| | `experiments` | A/B design (sample size, MDE, duration) and readout (SRM, lift, CI) | Repo `experiment-design` + `ab-test-analysis` |
| | `metric-movement-explainer` | Why a metric moved: mix vs. rate, drill-down, events | Repo |
| | `business-metrics` | SaaS, e-commerce, and product metrics; North Star / L1 / L2 hierarchy | Repo `business-metrics-calculator` + PM `metrics-review` hierarchy |
| | `statistical-analysis` | Descriptive stats, tests, outliers, statistical cautions | Data |
| 4 Present | `visualization` | One-message charts in Python, or a JSON spec for BI | Data `create-viz` + `data-visualization` + repo `visualization-builder` |
| | `dashboard` | Spec first, then a self-contained interactive HTML dashboard | Repo `dashboard-specification` + Data `build-dashboard` |
| | `data-storytelling` | Ranked insights, narrative, executive summary | Repo `data-storytelling` + `executive-summary` |
| | `recurring-report` | Weekly or monthly KPI report with flags and commentary | Repo + PM `metrics-review` cadences |
| 5 Control | `analysis-qa` | Self-QA or peer review with a ready / caveats / revise verdict | Repo `analysis-qa` + Data `validate-data` |
| | `explain-methodology` | Plain-language explanation of a method or a query | Repo |
| | `impact-quantification` | Low / base / high impact ranges with assumptions | Repo |
| | `analysis-documentation` | Assumptions log, reproducible write-up, retrospective | Repo |
| Agent | `analysis-reviewer` | Independent second-pass review with a SHIP / FIX FIRST verdict | Repo (paths updated) |

Each skill has a short `SKILL.md` (the workflow) and loads detail on demand from its own `references/`, `assets/` (templates), and `scripts/` (standalone Python CLIs using pandas, numpy, matplotlib; no network calls). The original SKILL.md bodies of merged skills are kept in each skill's `references/` for full detail.

## How to use

- **Start anywhere with the router**: `/analyst <question>` (in Claude Code it appears as `/analytics-stack:analyst`). You can also just ask; each skill's description tells Claude when to use it, and `analyst` hands off to the right one.
- **Quick intents** the router understands: "check my data", "why did X move", "plan an experiment", "review this SQL", "set up data context", "triage this request", "weekly report", "exec summary".
- **Answer format**: answer first, then the definition, the SQL or calculation behind every number, a confidence level, and at most two caveats.
- **Connect a warehouse** (optional): `.mcp.json` pre-configures BigQuery, Hex, Amplitude, Atlassian, and Definite. Snowflake and Databricks have no public MCP URL, so add your own server for them. Skills refer to the connected warehouse as `~~data warehouse`; see `CONNECTORS.md`. Without a connector, paste results or upload CSV, Excel, or Parquet files.
- **Scripts** run with Python 3. Install the packages once: `pip install -r requirements.txt` (from the plugin folder). Many scripts run a demo with `--demo` or with no arguments; `--help` lists the options. Skills call scripts by their full path inside the skill folder, and write generated files to `analysis-output/` in your working directory.

## Learn mode

Every skill ends with the same Learn mode section. It only turns on when you ask for it; otherwise skills just do the work. Say "teach me", "explain", "practice", or "quiz me" with a topic, for example:

- `/analyst learn A/B test sizing`
- "Teach me mix vs. rate decomposition, then quiz me."
- "Give me a practice case: DAU dropped 8% week over week."

Claude then explains why each step of the method exists, walks a small worked example with toy numbers, and asks 2-3 practice questions one at a time (case-style on request), grading answers on structure, definitions, sanity checks, trade-offs, and communication. The study path and question bank live in `skills/analyst/references/learn-mode-playbook.md`.

## Optional hooks (Claude Code)

Two hooks, adapted from the upstream repo, ship **switched off**. They do nothing unless you turn them on with an environment variable, so they are inert in Claude and in any session where the variable is unset.

| Hook | What it does | Turn on |
|---|---|---|
| SQL guard (`hooks/sql_guard.py`, PreToolUse) | Before a SQL query runs through Bash (psql, bq, snowsql, duckdb...) or a database connector, lints it. Destructive statements (DROP, DELETE, TRUNCATE, UPDATE...) trigger a confirmation prompt; risky patterns (join fan-out, LEFT JOIN filters, BETWEEN on dates, average of ratios, integer division) are added as warnings for Claude to verify. | `export ANALYTICS_STACK_SQL_GUARD=on` |
| Data-context check (`hooks/session_context.py`, SessionStart) | At session start, tells Claude whether the project has a `DATA_CONTEXT.md` to read, or suggests creating one with the `data-context` skill. | `export ANALYTICS_STACK_CONTEXT_HOOK=on` |

Add the `export` lines to your shell profile (e.g. `~/.zshrc`) and restart Claude Code. Both hooks fail open: any error exits silently and never blocks a session. Read the two files before enabling them.

The upstream slash commands and output style are folded into `analyst` (quick intents and answer format) rather than shipped separately.

## Install

**Claude Code**

```
/plugin marketplace add asafaviran1/asaf-claude-plugins
/plugin install analytics-stack@asaf-claude-plugins
```

Then install the Python packages once: `pip install -r requirements.txt` (from the installed plugin folder).

**Claude (app)**: download the `.plugin` file from the repository's Releases, or zip this folder (`zip -r analytics-stack.plugin . -x '*.DS_Store'`) and install it from the file.

## Credits and licenses

- Anthropic Data plugin and product-management plugin (`metrics-review` sections): Apache License 2.0, see `LICENSE-APACHE`.
- nimrodfisher/data-analytics-skills by Nimrod Fisher: MIT License, see `LICENSE-MIT`.
- Which skills were adapted from which source, and how they were modified: see `NOTICE`.
