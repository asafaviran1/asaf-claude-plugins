---
name: funnel-analysis
description: "Analyzes ordered conversion funnels from event logs or step counts: defines the steps and completion window, counts unique users who complete each step in order, computes step and overall conversion, drop-off, and time to convert, segments the funnel, and ranks leaks by value lost. Includes a corrected, timestamp-ordered funnel SQL pattern. Use when conversion is low and the drop-off point is unknown, a release may have hurt one step, comparing funnels by channel or device, or setting an experiment baseline. Not for retention over weeks or months (cohort-analysis) or explaining why an overall rate moved (metric-movement-explainer)."
---

# Funnel Analysis

> **Paths and outputs:** `scripts/`, `references/` and `assets/` paths in this skill are relative to this skill's own folder (the base directory shown when the skill loads), not to the working directory. Run scripts by their full path, e.g. `python3 "<skill-folder>/scripts/<script>.py" ...`, from any directory. Write generated files (CSVs, charts, reports) to `analysis-output/` in the working directory (create it if missing), never inside the plugin folder. Python packages: see the plugin's `requirements.txt`.

Find the step that loses the most value, then explain why.

## When to use
- Conversion is low and you need to know where users drop
- A release may have hurt one specific step
- Comparing funnels by channel, device, plan, or cohort
- Setting a baseline (and MDE) before an experiment
- Building a recurring funnel monitor

## Process
1. **Define steps and window**: the ordered events and the completion window (session, 24h, 7 days). Decide whether steps must happen in order and whether users can skip. Ambiguity here invalidates everything else. See `references/funnel_design_guide.md`.
2. **Build user-level counts**: from the event log (SQL or pandas), count users reaching each step within the window from their step-1 time. Count users, not events. Use the ordered, timestamp-based pattern in `references/ordered-funnel-sql.md` (SQL and pandas); presence-only flags per event ignore step order.
3. **Conversion and drop-off**: `scripts/funnel_analyzer.py --steps "Visited,Signed Up,Activated,Paid" --counts "10000,3200,1800,720"` (or `--csv` with step and count columns). Gives step and overall conversion, absolute drop-off, and the highest-impact step.
4. **Time to convert**: median, P75, and P95 time between steps from the event log. Long gaps signal friction even when drop-off looks normal.
5. **Segment**: run the funnel per channel, device, plan, or cohort and find where the worst segment diverges from the best. If overall conversion moved, check mix vs. rate with `metric-movement-explainer`.
6. **Prioritize and report**: rank leaks by users lost × value per conversion. Fill `assets/funnel_report_template.md` with recommendations and the next experiment (see `experiments`).

## Inputs the skill needs
- Required: event log (`user_id`, `event_name`, `timestamp`) or step counts
- Required: ordered steps and completion window
- Optional: segment columns, value per conversion

## Output
- Funnel table: step, users, step conversion, overall conversion, drop-off
- Biggest leak with estimated value at stake
- Segment comparison, time-to-convert stats, recommendations

## Common traps
- Counting events instead of unique users
- Presence-only flags (`MAX(CASE WHEN event = ...)` per user), which ignore step order and count users who skipped a step
- Mixing time windows across segments or periods
- Comparing funnels with different traffic mix and calling it a conversion change
- Optimizing the biggest percentage drop instead of the biggest value lost

## Learn mode

Only when the user asks to learn or practice this method ("learn", "teach me", "explain", "practice", "quiz me"); otherwise just do the work:
1. Explain the reasoning behind each step of the workflow above: why it exists and what goes wrong without it. Draw on this skill's reference files.
2. Walk through a small worked example with concrete numbers (invent a toy dataset if none is given, and say it is invented).
3. Ask 2-3 practice questions one at a time (case-style if the user is preparing for interviews); critique each answer against the workflow and the common traps, then show what a strong answer looks like.

Worked-example seed: the three-user example in references/ordered-funnel-sql.md: compare presence-only and ordered counts step by step.
