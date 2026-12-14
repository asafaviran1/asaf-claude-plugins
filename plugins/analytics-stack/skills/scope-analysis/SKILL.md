---
name: scope-analysis
description: "Triages and scopes an analytics request before any SQL is written, then plans the work. Triage mode classifies the ask (lookup, recurring, diagnostic, decision, exploration, validation), asks the five questions that matter, prioritizes, and drafts the reply or a quick answer. Plan mode breaks a scoped question into answerable sub-questions, checks data availability, sequences the work, estimates effort, and logs risks. Use for vague or ad-hoc asks (\"can you look into X?\", \"quick question\", \"can you pull...\"), \"how would you approach this?\", \"how long will this take?\", prioritizing a request queue, or practicing case-style analytics interview openings. Not for running the analysis itself (the analyst router hands off to the method skills) or for agreeing a metric's definition (data-definitions)."
---

# Scope Analysis

> **Paths and outputs:** `scripts/`, `references/` and `assets/` paths in this skill are relative to this skill's own folder (the base directory shown when the skill loads), not to the working directory. Run scripts by their full path, e.g. `python3 "<skill-folder>/scripts/<script>.py" ...`, from any directory. Write generated files (CSVs, charts, reports) to `analysis-output/` in the working directory (create it if missing), never inside the plugin folder. Python packages: see the plugin's `requirements.txt`.

Most wasted analyst time starts with a request nobody scoped. Spend five minutes deciding what kind of request this is, then fifteen planning it, before touching data.

## When to use
- A stakeholder sends a vague or ad-hoc request
- Agreeing what "done" looks like for a new analysis
- Ranking a queue of requests
- A multi-step analysis with uncertain data or a hard deadline
- Someone asks "how would you approach this?" or "when can I have it?"

## Process

**Triage mode** (every request)
1. **Classify**: lookup, recurring, diagnostic, decision analysis, exploration, or validation, using section 1 of `references/request_triage_matrix.md`.
2. **Ask the five questions**: decision, audience, definition, precision, deadline. No decision behind it means exploration, so scope it down. Reply template: "Clarify before starting" in `assets/reply_templates.md`.
3. **Prioritize**: decision value × urgency × effort (section 3 of the matrix): do now, schedule, or redirect to self-serve. A request seen twice is an automation candidate (`recurring-report`).
4. **Lookups: answer fast** with the "Quick answer" template: precise metric, number, definition, source, freshness, one line of context.
5. **Bigger asks: intake and sign-off**: run `assets/interview_guide.md`; calibrate rigor with `references/decision_maker_framework.md`; resolve ambiguity with `references/elicitation_techniques.md`. Write `assets/requirements_doc_template.md`, then `assets/analysis_brief_template.md`.

**Plan mode** (scoped, multi-step work)
6. **Decompose**: issue tree of sub-questions, each answerable with one query or calculation and tied to a hypothesis (`references/scoping_framework.md`). Drop any sub-question that would not change the conclusion.
7. **Check data**: per sub-question, tables marked confirmed / likely / unknown. Unknowns are blockers; profile new sources with `explore-data`.
8. **Sequence and estimate**: riskiest or most decisive sub-question first; mark parallel work. Effort from `references/effort_estimation.md`, with QA and write-up at 30-40% of the total. Cut scope, not rigor.
9. **Log risks and write the plan**: `references/risks_dependencies.md`, then `assets/analysis_plan_template.md` (and `assets/kickoff_doc_template.md` for a stakeholder kickoff). Start an assumptions log with `analysis-documentation`.

Full source procedures: `references/triage-playbook.md`, `references/planning-playbook.md`.

## Inputs the skill needs
- Required: the request as received (however vague)
- Optional: requester role, other stakeholders, deadline, known data sources, related past work

## Output
- Classification, priority score, and a ready-to-send reply (clarifying questions, quick answer, scope proposal, redirect, or deferral)
- For bigger asks: signed-off requirements doc and analysis brief
- Analysis plan: sub-questions, data needs, sequence, estimates, risks

## Common traps
- Answering the literal question instead of the decision behind it
- A week of precision when a directional answer today was enough
- Silently swapping the metric definition to fit the data available
- Finding data gaps on day 3 instead of hour 1
- Doing the easy parts first and the decisive part last

## Learn mode

Only when the user asks to learn or practice this method ("learn", "teach me", "explain", "practice", "quiz me"); otherwise just do the work:
1. Explain the reasoning behind each step of the workflow above: why it exists and what goes wrong without it. Draw on this skill's reference files.
2. Walk through a small worked example with concrete numbers (invent a toy dataset if none is given, and say it is invented).
3. Ask 2-3 practice questions one at a time (case-style if the user is preparing for interviews); critique each answer against the workflow and the common traps, then show what a strong answer looks like.

Worked-example seed: a VP writes "Can you look into why churn is up?": classify it, ask the five questions, and turn it into a four-branch issue tree.
