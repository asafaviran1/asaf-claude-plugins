---
name: visualization
description: "Chooses the right chart for one clear message and builds it in Python (matplotlib, seaborn, plotly) with a takeaway title, direct labels, honest axes, readable number formats, and colorblind-safe styling, or emits a JSON chart spec to hand to a BI tool. Use when turning query results or a DataFrame into a chart, picking a chart type for a trend, comparison, distribution, or relationship, fixing a cluttered or misleading chart, making charts for a deck or report that must work without a presenter, or adding hover and zoom with plotly. Not for multi-chart interactive dashboards with KPI cards and filters (dashboard) or for structuring the story a deck tells (data-storytelling)."
---

# Visualization

> **Paths and outputs:** `scripts/`, `references/` and `assets/` paths in this skill are relative to this skill's own folder (the base directory shown when the skill loads), not to the working directory. Run scripts by their full path, e.g. `python3 "<skill-folder>/scripts/<script>.py" ...`, from any directory. Write generated files (CSVs, charts, reports) to `analysis-output/` in the working directory (create it if missing), never inside the plugin folder. Python packages: see the plugin's `requirements.txt`.

Every chart makes one point a reader gets in five seconds. The title states the point; the design makes it obvious.

## When to use
- Turning results or a DataFrame into a chart
- Choosing a chart type for a specific message
- A chart is cluttered, misleading, or doesn't land
- Consistent, accessible styling across a report

## Process
1. **Write the message first**: one sentence ("Mobile churn is 2x desktop"). No message, no chart.
2. **Pick the form from the message type**: comparison → bar (horizontal when labels are long); trend → line; part-to-whole → stacked bar (pie only for 2-3 parts); distribution → histogram or box; relationship → scatter; two dimensions → heatmap; many groups → small multiples. Suggest a type with `scripts/chart_builder.py --recommend --data-type comparison --categories 6`. Guides: `references/chart_selection_guide.md` and the selection tables in `references/python-chart-patterns.md`.
3. **Get and aggregate the data**: query with `sql` or use the provided data, aggregated to the chart's grain. Never let the plotting library aggregate silently.
4. **Build**:
   - Quick static chart: `scripts/chart_builder.py --plot bar --labels "A,B,C" --values "10,20,15" --title "B leads on revenue"` (also `--plot line`, `--plot horizontal-bar`); `--spec-only` prints a JSON spec for a BI tool.
   - Full control: matplotlib/seaborn code patterns (line, bar, histogram, heatmap, small multiples, number formatters) in `references/python-chart-patterns.md`; interactive hover and zoom with plotly from the same file.
   - Axes set deliberately: bars start at zero, lines may not; format numbers as 45.2%, $1.2M, 2.3K.
5. **Apply hierarchy**: highlight the series that carries the message and grey the rest; remove heavy gridlines, borders, and legends that could be direct labels (`references/visual_design_principles.md`).
6. **Annotate**: takeaway title, direct labels, reference lines (target, prior period), event markers, source and data date.
7. **Check and deliver**: readable at display size, works in greyscale and for color-blind readers (accessibility checklist in `references/python-chart-patterns.md`), message clear in five seconds. Save PNG/SVG (or HTML for plotly) and show the code. For a larger deliverable, record it in `assets/viz_spec_template.md`.

Workflow and examples: `references/chart-workflow.md`; repo procedure: `references/chart-design-procedure.md`.

## Inputs the skill needs
- Required: the data (at the right grain) and the single message
- Required: audience and medium (slide, report, dashboard, email)
- Optional: brand colors, accessibility requirements, static vs. interactive

## Output
- Chart file (PNG/SVG/HTML) with the code that produced it, or a JSON chart spec
- Optional viz spec: message, data source, chart type, annotations, export settings

## Common traps
- Titles that name variables ("Churn by device") instead of stating the finding
- Truncated bar axes exaggerating differences
- Rainbow palettes, more than ~6 colors, or red/green as the only distinction
- Dual y-axes implying correlation; pie charts with many slices; 3D effects

## Learn mode

Only when the user asks to learn or practice this method ("learn", "teach me", "explain", "practice", "quiz me"); otherwise just do the work:
1. Explain the reasoning behind each step of the workflow above: why it exists and what goes wrong without it. Draw on this skill's reference files.
2. Walk through a small worked example with concrete numbers (invent a toy dataset if none is given, and say it is invented).
3. Ask 2-3 practice questions one at a time (case-style if the user is preparing for interviews); critique each answer against the workflow and the common traps, then show what a strong answer looks like.

Worked-example seed: monthly revenue for 6 regions: pick the chart, write the takeaway title, and decide what to highlight and what to grey out.
