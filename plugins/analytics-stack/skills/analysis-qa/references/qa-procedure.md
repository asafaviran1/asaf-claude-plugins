> Adapted from nimrodfisher/data-analytics-skills skill `analysis-qa` (MIT); modified.

# Analysis QA

One skill, two modes:
- **Self-QA**: you built it; check it before you send it.
- **Peer review**: someone else built it; give structured feedback and sign off.

## When to use
- Before sharing any output: dashboard, report, ad-hoc number, model, written findings
- Reviewing a teammate's analysis that will influence a real decision
- A/B test conclusions, production dashboards, anything cited externally
- A number "looks off" and you need a systematic check, not a hunch

## Process
1. **Set mode and scope**: self-QA or peer review? For peer review, agree on scope with the author (logic, stats, code, presentation) using `references/peer_review_framework.md`.
2. **Run automated checks**: `scripts/qa_runner.py` on the output file for numeric, structural, and formatting issues.
3. **Check the logic**: work through `references/qa_checklist_master.md` (framing → sourcing → transformations → stats → findings → presentation) and `references/analytical_rigor_checklist.md` (does the method answer the question? does the data support the conclusion?).
4. **Hunt known errors**: cross-check `references/common_analysis_errors.md`: join fan-out, wrong denominator, survivorship, Simpson's paradox, wrong date column, double counting.
5. **Review code/SQL**: if code is involved, apply `references/code_review_for_analysis.md` (reproducibility, correctness, readability).
6. **Verify assumptions**: each assumption has a source and is documented. If an uncertain one drives the conclusion, sensitivity-test it.
7. **Record the outcome**:
   - Self-QA: fill `assets/qa_signoff_template.md` (issues, fixes, ship / don't ship).
   - Peer review: write feedback in `assets/peer_review_template.md` as must-fix / should-fix / optional. The author replies in `assets/review_response_template.md`. Sign off once all must-fix items are closed.

## Inputs the skill needs
- Required: the output to check (CSV, notebook, SQL + result, doc, dashboard spec)
- Required: the original question or brief
- Optional: reviewer name, audience, review scope

## Output
- Automated QA report
- Checklist with pass/fail per section
- Sign-off (`qa_signoff_template.md`) or categorized review + response log

## Common traps
- Checking only that the query runs. Wrong-but-plausible numbers are the real risk.
- Tie-out skipped: always reconcile at least one headline number against an independent source
- Feedback like "this is unclear". Say what is unclear and what would fix it.
