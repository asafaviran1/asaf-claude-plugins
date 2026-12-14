---
name: dashboard
description: "Specs a dashboard first, then builds it. The spec covers a one-sentence purpose, users, 3-5 hero KPIs with comparisons, metric hierarchy, layout wireframe, filters and drill-downs, data sources, refresh, owner, and success criteria. The build produces a single self-contained interactive HTML file with KPI cards, Chart.js charts, filters that update every view, and sortable tables, from live query results, pasted data, a CSV, or labeled sample data. Use when planning, redesigning, or building a dashboard, aligning stakeholders on what it should show, writing requirements for a BI developer (Tableau, Looker, Power BI, Metabase), or needing a shareable browser-openable report. Not for a single chart (visualization) or a periodic written KPI update (recurring-report)."
---

# Dashboard

> **Paths and outputs:** `scripts/`, `references/` and `assets/` paths in this skill are relative to this skill's own folder (the base directory shown when the skill loads), not to the working directory. Run scripts by their full path, e.g. `python3 "<skill-folder>/scripts/<script>.py" ...`, from any directory. Write generated files (CSVs, charts, reports) to `analysis-output/` in the working directory (create it if missing), never inside the plugin folder. Python packages: see the plugin's `requirements.txt`.

Most dashboards fail because nobody wrote down which decision they serve. Spec first (one page), build second (one HTML file).

## When to use
- A new dashboard needs a brief, or an unused one needs a redesign
- Stakeholders disagree on what it should show
- Handing requirements to a BI developer
- A shareable, self-contained interactive report is needed now

## Process

**Spec** (always; keep it to one page for small builds)
1. **One-sentence purpose**: "This dashboard helps [audience] answer [question] so they can [decision]." If it doesn't fit, split the dashboard (`references/dashboard_design_principles.md`).
2. **Users**: per audience, visit frequency, the question they bring, technical comfort. Different needs usually mean different dashboards, not more filters.
3. **Metric hierarchy**: 3-5 hero KPIs, each with a comparison (prior period, target) and agreed definition (`data-definitions`); supporting metrics; detail. More than 10-12 metrics means it does too much.
4. **Layout and interactivity**: hero numbers → trends → breakdowns → detail table, most important top-left. Justify every filter and drill path (`references/dashboard_requirements_guide.md`).
5. **Data and success**: per metric source, logic, refresh frequency, owner; success criteria (weekly active viewers, fewer ad-hoc requests). Fill `assets/dashboard_spec_template.md`. Stop here if a BI developer builds it.

**Build** (self-contained HTML; patterns in `references/html-dashboard-build.md`)
6. **Gather data**: query via `sql` and a `~~data warehouse` connector, parse pasted or uploaded data, or generate realistic sample data and label it as sample. Pre-aggregate large data before embedding.
7. **Assemble the file** from the base template: header with filters, KPI cards (value, label, change vs. comparison), primary and secondary Chart.js charts (line for trends, bar for comparisons, doughnut under 6 parts, stacked or bar-plus-line combos), sortable detail table. Data embedded as JSON; no other external fetches.
8. **Wire interactivity**: dropdown and date-range filters feeding one combined filter function that updates every chart, KPI, and table; tooltips; number formatting.
9. **Check and deliver**: KPI numbers tie to the source query, filters change every view consistently, charts follow `visualization` rules (zero-based bars, takeaway titles), layout holds on a narrow screen. Save with a descriptive name, open it, and explain how to refresh the data.

## Inputs the skill needs
- Required: the business question and primary audience; candidate metrics
- Optional: data source or data, refresh schedule, BI tool, branding, dashboard to replace

## Output
- Dashboard spec: purpose, users, metric hierarchy, wireframe, interactivity, data sources, success criteria
- Self-contained interactive HTML dashboard (when building)

## Common traps
- "Show everything" dashboards with no purpose sentence
- KPIs without a comparison, so a number means nothing alone
- Filters standing in for separate audiences' needs
- No owner or refresh SLA, so it goes stale silently
- Embedding raw row-level data until the file is too slow to open

## Learn mode

Only when the user asks to learn or practice this method ("learn", "teach me", "explain", "practice", "quiz me"); otherwise just do the work:
1. Explain the reasoning behind each step of the workflow above: why it exists and what goes wrong without it. Draw on this skill's reference files.
2. Walk through a small worked example with concrete numbers (invent a toy dataset if none is given, and say it is invented).
3. Ask 2-3 practice questions one at a time (case-style if the user is preparing for interviews); critique each answer against the workflow and the common traps, then show what a strong answer looks like.

Worked-example seed: a sales dashboard for a VP: write the purpose sentence, choose 4 hero KPIs with comparisons, and sketch the layout.
