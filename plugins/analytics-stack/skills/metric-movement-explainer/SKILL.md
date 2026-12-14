---
name: metric-movement-explainer
description: "Explains why a metric changed with numbers that add up: tests whether the move is real, rules out data issues, decomposes it (mix vs. rate for ratio metrics, volume vs. value for totals, factor changes for products), drills down one dimension at a time, and matches the timing to events. Use when a key metric dropped or spiked and someone asks why, for \"is this real or noise?\", post-mortems on business metrics, or \"metric X dropped 10%\" practice cases. Not for two sources disagreeing on the same number (metric-reconciliation) or long-run trend and seasonality (time-series-analysis)."
---

# Metric Movement Explainer

> **Paths and outputs:** `scripts/`, `references/` and `assets/` paths in this skill are relative to this skill's own folder (the base directory shown when the skill loads), not to the working directory. Run scripts by their full path, e.g. `python3 "<skill-folder>/scripts/<script>.py" ...`, from any directory. Write generated files (CSVs, charts, reports) to `analysis-output/` in the working directory (create it if missing), never inside the plugin folder. Python packages: see the plugin's `requirements.txt`.

The question every analyst gets weekly: *"Why did X change?"* This skill answers it with numbers that add up: "paid social explains 71% of the drop, mostly from mix", not a list of guesses.

## When to use
- A key metric dropped or spiked and someone wants to know why
- Deciding whether a change is real signal or noise
- A dashboard number "looks wrong" and you need to rule out data issues first
- Writing a post-mortem for an incident that hit business metrics
- Explaining a past trend change (weeks or months ago)

## Process
1. **Pin down the metric**: exact definition, filters, grain, and comparison (WoW, MoM, YoY, vs. target). "Revenue fell" is not specific enough to investigate.
2. **Is it real?** Compare the new value to the trailing 4–8 periods (same weekday/season where relevant): z = (value − mean) / std. Within ±1.5σ, report it as normal variation and stop.
3. **Rule out data issues first**: freshness/partial periods, tracking or definition changes, filter drift, late-arriving data, time zones. See section 5 of `references/decomposition_guide.md`. State which checks passed.
4. **Decompose the metric**: pick the tree for the metric type (see `references/decomposition_guide.md`):
   - Ratio metric: `scripts/metric_decomposition.py --mode rate` → mix vs. rate effect per segment
   - Additive metric: `scripts/metric_decomposition.py --mode total` → volume vs. value effect per segment
   - Product (traffic × CVR × AOV): % change of each factor
5. **Drill down one level at a time**: within the top-contributing segment, decompose by the next dimension (`scripts/drilldown_analyzer.py --csv data.csv --metric revenue --dimension region product_line --period-col month --period-a A --period-b B`). If no segment explains >30%, the cause is systemic, so go to the timeline.
6. **Match to events and test hypotheses**: align the change date with releases, campaigns, pricing, outages, and seasonality. Accept or reject each hypothesis with evidence. See `references/hypothesis_testing_guide.md` and `references/rca_framework.md`.
7. **Write the answer**: headline first, with the quantified driver, rejected hypotheses, data checks passed, confidence, and next actions. Use `assets/rca_report_template.md`.

## Inputs the skill needs
- Required: metric definition and values for both periods (≥30 days of history to test variance)
- Required: data broken down by dimensions (channel, region, platform, segment, plan)
- Optional: change/incident log (releases, campaigns, outages), the decision that depends on the answer

## Output
- One-paragraph answer, e.g.: *"Conversion fell 14% (4.1% → 3.5%). 89% is mix: paid-social traffic grew from 20% to 41% of sessions at half the average conversion rate. Channel-level rates were flat. Data freshness and tracking checks passed."*
- Contribution table (CSV via `--save`) with mix/rate or volume/value per segment
- RCA report (`assets/rca_report_template.md`) with evidence, rejected hypotheses, and recommendations

## Common traps
- Drilling into dimensions before decomposing, which ends in 20 charts and no answer
- Calling a mix shift a "conversion problem" (Simpson's paradox)
- Comparing a partial current period to a full prior period
- Reporting the biggest *absolute* segment change instead of its share of the total change
- Stopping at "what" (the segment) without the "why" (the event that moved it)

## Learn mode

Only when the user asks to learn or practice this method ("learn", "teach me", "explain", "practice", "quiz me"); otherwise just do the work:
1. Explain the reasoning behind each step of the workflow above: why it exists and what goes wrong without it. Draw on this skill's reference files.
2. Walk through a small worked example with concrete numbers (invent a toy dataset if none is given, and say it is invented).
3. Ask 2-3 practice questions one at a time (case-style if the user is preparing for interviews); critique each answer against the workflow and the common traps, then show what a strong answer looks like.

Worked-example seed: conversion falls from 4.1% to 3.5% while each channel's rate is flat: split the change into mix and rate effects.
