---
name: analysis-documentation
description: "Documents an analysis across its life: an assumptions log while working, a reproducible write-up when done, and a retrospective afterwards. Use when finalizing or handing off an analysis, archiving recurring work, tracking analytical assumptions and decisions for audit, or capturing lessons learned. Not for explaining a method to stakeholders (explain-methodology) or defining metrics (data-definitions)."
---

# Analysis Documentation

> **Paths and outputs:** `scripts/`, `references/` and `assets/` paths in this skill are relative to this skill's own folder (the base directory shown when the skill loads), not to the working directory. Run scripts by their full path, e.g. `python3 "<skill-folder>/scripts/<script>.py" ...`, from any directory. Write generated files (CSVs, charts, reports) to `analysis-output/` in the working directory (create it if missing), never inside the plugin folder. Python packages: see the plugin's `requirements.txt`.

Covers the full life of an analysis. Use the part that fits the moment:

| Moment | Part | Artifact |
|---|---|---|
| While working | Assumptions log | `assets/assumptions_log_template.md` |
| When done | Analysis write-up | `assets/analysis_doc_template.md` |
| After delivery | Retrospective | `assets/retrospective_template.md` |

## When to use
- Starting an analysis with real scope, method, or data-quality choices (log assumptions)
- Finalizing, handing off, or archiving an analysis so it can be rerun
- Preparing for peer review, audit, or a regulated environment
- After a project ends, or goes wrong, to capture what to repeat or fix

## Process
1. **Log assumptions as you go**: start a log with `scripts/assumptions_tracker.py`. Record data, business-logic, and statistical assumptions, each with rationale and confidence (H/M/L). See `references/assumption_categories.md`. Run `scripts/assumptions_tracker.py --report` to list high-impact, low-confidence assumptions that need validating.
2. **Calibrate the write-up to the reader**: technical, business, or both (tiered). See `references/audience_depth_guide.md`.
3. **Write context and data**: the business question, who asked, the decision it informs. For each source: table, date range, row count, filters, known issues.
4. **Write method and results**: the approach, tool versions, key decisions and alternatives (link the assumptions log), then results in order of importance with captioned visuals.
5. **Make it reproducible**: data access, environment, execution order. Someone else should be able to rerun it. Assemble in `assets/analysis_doc_template.md`.
6. **Run a retrospective (larger projects)**: within a week of delivery, time-boxed. Use `references/retro_frameworks.md` (Start/Stop/Continue or 4Ls) and compare plan vs. actual. Apply 5-whys to problems. Fill `assets/retrospective_template.md`.
7. **Keep reusable learnings**: decide where each learning lives (template, checklist, team norm) via `references/learning_capture.md`, and log it in `assets/learnings_log_template.md`.

## Inputs the skill needs
- Required: business question and the decision it informs
- Required: final code (SQL/Python/notebook) and outputs
- Optional: data source details, methodological choices, stakeholder-defined rules, original plan (for the retro)

## Output
- Assumptions log (JSON + `assumptions_log_template.md`) with critical assumptions flagged
- Analysis document covering context, data, method, results, and reproducibility
- Retrospective with action owners, plus learnings-log entries

## Common traps
- Writing assumptions down after the fact. Log them when the choice is made.
- Documentation that explains what was done but not why alternatives were rejected
- "Reproducible" docs that rely on a local file path or an undocumented filter

## Learn mode

Only when the user asks to learn or practice this method ("learn", "teach me", "explain", "practice", "quiz me"); otherwise just do the work:
1. Explain the reasoning behind each step of the workflow above: why it exists and what goes wrong without it. Draw on this skill's reference files.
2. Walk through a small worked example with concrete numbers (invent a toy dataset if none is given, and say it is invented).
3. Ask 2-3 practice questions one at a time (case-style if the user is preparing for interviews); critique each answer against the workflow and the common traps, then show what a strong answer looks like.

Worked-example seed: a pricing analysis with three assumptions: log each with rationale and confidence and flag the one to validate first.
