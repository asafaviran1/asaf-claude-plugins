---
name: data-storytelling
description: "Turns analysis findings into a decision. Synthesizes findings into ranked insights (so what, why, now what; impact x confidence x actionability), narrates the top ones with one central message and a framework (Situation-Complication-Resolution, Before-After-Bridge, pyramid principle), and condenses them into a 1-2 page executive summary in plain business language with a jargon and readability check. Use when results are a pile of stats with no \"so what\", for \"what does this mean for us?\", \"the bottom line\", a board or leadership brief, a 1-pager, a deck storyline, translating p-values or model output for non-analysts, or practicing how to present findings. Not for explaining how a number was computed (explain-methodology), sizing the dollar impact (impact-quantification), or a weekly KPI update (recurring-report)."
---

# Data Storytelling

> **Paths and outputs:** `scripts/`, `references/` and `assets/` paths in this skill are relative to this skill's own folder (the base directory shown when the skill loads), not to the working directory. Run scripts by their full path, e.g. `python3 "<skill-folder>/scripts/<script>.py" ...`, from any directory. Write generated files (CSVs, charts, reports) to `analysis-output/` in the working directory (create it if missing), never inside the plugin folder. Python packages: see the plugin's `requirements.txt`.

Three stages, in order: **synthesize** findings into ranked insights, **narrate** the top ones, **condense** for the senior reader. Start later only when the earlier stage is already done.

## When to use
- Many statistics, no clear "so what"; findings need ranking
- A deck or report reads like a data dump and needs a storyline
- An executive wants the bottom line in ten minutes, or a board section summarizes a workstream
- Technical results must be understood by a business audience

## Process

**Stage 1: Synthesize**
1. **Findings as facts**: every meaningful trend, comparison, anomaly. No interpretation yet.
2. **So What → Why → Now What** for each (`references/insight_framework.md`).
3. **Quantify and rank**: an impact number per insight (order of magnitude is fine), scored impact × confidence × actionability, 1-3 each (`references/prioritization_guide.md`). Flag contradictions and the data that would resolve them.
4. **Insight brief**: top 3-5 in `assets/insight_brief_template.md`. Stop here if only the brief is needed.

**Stage 2: Narrate**
5. **One central message**: the single thing the audience should know and do. Two messages means two presentations.
6. **Framework**: Situation-Complication-Resolution for problems, Before-After-Bridge for impact (`references/narrative_frameworks.md`); conclusion first, evidence second (`references/pyramid_principle_guide.md`).
7. **Draft with data woven in**: round numbers, one visual per beat with an annotated takeaway (charts via `visualization`; `references/data_writing_guide.md`). Hook with a surprising stat; close with decision, owner, deadline. Assemble in `assets/narrative_template.md`.

**Stage 3: Condense** (executive summary)
8. **Match the reader**: persona from `references/stakeholder_personas.md`; keep only decision-relevant insights, each with a number (`references/executive_communication.md`).
9. **Translate**: stats language to business language with `references/translation_pattern_library.md` ("p < 0.05" → "very unlikely to be chance") and `references/metaphor_bank.md`; technical detail goes to an appendix.
10. **Check readability**: `scripts/jargon_detector.py --input draft.md` and `scripts/readability_scorer.py --input draft.md`; target grade ≤ 10 for executives.
11. **Decision block**: each recommendation with what, who, expected outcome, by when; end with the decision needed, cost, expected return, deadline. Use `assets/executive_summary_template.md` (or `assets/translation_template.md` for a side-by-side version). Run `analysis-qa` on every number before sending.

Repo procedures: `references/storytelling-procedure.md`, `references/exec-summary-procedure.md`.

## Inputs the skill needs
- Required: the findings (stats, charts, model outputs)
- Required: audience role and the decision they own
- Optional: business goals or OKRs, confidence per finding, format and length limits

## Output
- Insight brief, narrative with a visual per beat, and/or a 1-2 page executive summary
- Jargon and readability report, before and after

## Common traps
- Leading with method instead of the answer
- Insights with no number ("significant growth") are observations
- A high-impact, low-confidence finding presented as a conclusion; label it a hypothesis
- Hedge words everywhere; state confidence once, explicitly
- Dropping every caveat; keep the one that could change the decision

## Learn mode

Only when the user asks to learn or practice this method ("learn", "teach me", "explain", "practice", "quiz me"); otherwise just do the work:
1. Explain the reasoning behind each step of the workflow above: why it exists and what goes wrong without it. Draw on this skill's reference files.
2. Walk through a small worked example with concrete numbers (invent a toy dataset if none is given, and say it is invented).
3. Ask 2-3 practice questions one at a time (case-style if the user is preparing for interviews); critique each answer against the workflow and the common traps, then show what a strong answer looks like.

Worked-example seed: five findings from a churn analysis: rank them by impact x confidence x actionability and write an SCR headline for the CFO.
