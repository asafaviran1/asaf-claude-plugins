---
name: analysis-qa
description: "Quality-checks an analysis before it reaches stakeholders, as self-QA or as a structured peer review. Reviews question framing, population and metric definitions, and comparison fairness; spot-checks calculations; hunts known pitfalls (join explosion, denominator shifting, average of averages, survivorship and selection bias, incomplete periods, time zones, Simpson's paradox); checks charts for distortion and conclusions for support; and ends in a verdict: ready to share, share with caveats, or needs revision. Use when asked to check, review, sanity-check, or sign off on a report, dashboard, SQL result, A/B readout, or notebook, or \"can I trust these numbers?\" / \"is this ready to share?\". Not for profiling raw data (explore-data) or reviewing one query's SQL (sql). For an independent second pass, use the analysis-reviewer agent."
---

# Analysis QA

> **Paths and outputs:** `scripts/`, `references/` and `assets/` paths in this skill are relative to this skill's own folder (the base directory shown when the skill loads), not to the working directory. Run scripts by their full path, e.g. `python3 "<skill-folder>/scripts/<script>.py" ...`, from any directory. Write generated files (CSVs, charts, reports) to `analysis-output/` in the working directory (create it if missing), never inside the plugin folder. Python packages: see the plugin's `requirements.txt`.

Wrong-but-plausible numbers are the real risk, not queries that fail. Two modes:
- **Self-QA**: you built it; check it before sending.
- **Peer review**: someone else built it; give structured feedback and sign off.

## When to use
- Before sharing any dashboard, report, ad-hoc number, model, or written finding
- Reviewing a teammate's analysis that will drive a real decision
- A/B conclusions, production dashboards, anything cited externally
- A number "looks off" and needs a systematic check

## Process
1. **Set mode and scope**: self-QA or peer review; for peer review agree scope (logic, stats, code, presentation) with the author (`references/peer_review_framework.md`).
2. **Methodology**: does the analysis answer the question asked? Right tables and time range, correct population, metric definitions that match how stakeholders understand them, a fair baseline (`references/analytical_rigor_checklist.md`).
3. **Automated checks** on output files: `scripts/qa_runner.py --input results.csv --output qa.json` for numeric, structural, and formatting issues.
4. **Pre-delivery checklist**: data quality, calculation, reasonableness, presentation (`references/qa_checklist_master.md` and the checklist in `references/validation-pitfalls.md`).
5. **Hunt known pitfalls**: join explosion, survivorship bias, incomplete-period comparison, denominator shifting, average of averages, time-zone mismatch, selection bias, Simpson's paradox, double counting (`references/validation-pitfalls.md`, `references/common_analysis_errors.md`).
6. **Spot-check numbers**: recompute 1-3 key figures independently, subtotals sum to totals, percentages near 100%, YoY/MoM use the right base periods, filters applied consistently. Tie at least one headline number to an independent source; magnitude checks and red flags in `references/validation-pitfalls.md`.
7. **Code and SQL**: reproducibility and correctness per `references/code_review_for_analysis.md`; run queries through the `sql` review steps.
8. **Charts and conclusions**: zero-based bars, consistent scales, titles that match the data; conclusions supported, alternatives acknowledged, confidence matching the evidence. Sensitivity-test any uncertain assumption that drives the conclusion.
9. **Verdict and record**:
   - Self-QA: **Ready to share** / **Share with caveats** (list them) / **Needs revision** (prioritized fixes) in `assets/qa_signoff_template.md`.
   - Peer review: must-fix / should-fix / optional in `assets/peer_review_template.md`; the author answers in `assets/review_response_template.md`; sign off when all must-fix items close.

Repo procedure: `references/qa-procedure.md`.

## Inputs the skill needs
- Required: the output to check (CSV, notebook, SQL and result, doc, dashboard spec) and the original question or brief
- Optional: reviewer, audience, review scope

## Output
- Validation report: verdict, methodology review, issues by severity, calculation spot-checks, chart review, required caveats
- Sign-off, or categorized review plus response log

## Common traps
- Checking only that the query runs
- Skipping the tie-out to an independent source
- Feedback like "this is unclear"; say what is unclear and what would fix it
- Comparing a partial current period with a full prior period

## Learn mode

Only when the user asks to learn or practice this method ("learn", "teach me", "explain", "practice", "quiz me"); otherwise just do the work:
1. Explain the reasoning behind each step of the workflow above: why it exists and what goes wrong without it. Draw on this skill's reference files.
2. Walk through a small worked example with concrete numbers (invent a toy dataset if none is given, and say it is invented).
3. Ask 2-3 practice questions one at a time (case-style if the user is preparing for interviews); critique each answer against the workflow and the common traps, then show what a strong answer looks like.

Worked-example seed: a churn analysis comparing a 28-day February with a 31-day January: find the incomplete-period and denominator problems.
