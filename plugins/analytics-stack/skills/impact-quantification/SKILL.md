---
name: impact-quantification
description: "Puts a defensible number on a finding or recommendation (revenue, cost savings, risk reduction) as a low / base / high range with documented assumptions and sensitivity. Use for \"how much is this worth?\", sizing an opportunity, ROI of a recommendation, a business case, ranking initiatives by impact, converting an A/B lift into annual dollars, or practicing sizing questions. Not for computing standard KPIs (business-metrics) or for the experiment readout itself (experiments)."
---

# Impact Quantification

> **Paths and outputs:** `scripts/`, `references/` and `assets/` paths in this skill are relative to this skill's own folder (the base directory shown when the skill loads), not to the working directory. Run scripts by their full path, e.g. `python3 "<skill-folder>/scripts/<script>.py" ...`, from any directory. Write generated files (CSVs, charts, reports) to `analysis-output/` in the working directory (create it if missing), never inside the plugin folder. Python packages: see the plugin's `requirements.txt`.

An insight without a number is an observation. A number without a range is a guess presented as a fact.

## When to use
- Sizing an opportunity found in an analysis
- ROI or a business case for a recommendation
- Ranking a backlog of initiatives by impact
- Translating an experiment lift into annual revenue

## Process
1. **Classify the impact**: revenue growth, cost reduction, risk reduction, or efficiency. Each has its own formula family. See `references/impact_quantification_framework.md`.
2. **Gather inputs**: baseline, affected population, expected change, time horizon. Mark each input as measured or estimated.
3. **Point estimate**:
   - Revenue: `scripts/revenue_impact.py --model conversion_lift --baseline-volume 10000 --lift-pct 0.02 --avg-order-value 85 --periods 12` (also `retention_improvement`, `upsell`)
   - Cost: `scripts/cost_savings.py --model headcount_efficiency --hours-saved 5 --hourly-cost 80 --headcount 20 --periods 12` (also `error_reduction`, `infrastructure`)
4. **Range**: `scripts/confidence_interval.py --base <estimate> --cv 0.3` (or `--low-mult/--high-mult`). Never deliver one number.
5. **Assumptions and sensitivity**: document every estimated input using `references/assumption_documentation.md`. Name the input the result is most sensitive to.
6. **Package**: `assets/impact_estimate_template.md` (range, assumptions, confidence, recommendation) or `assets/business_case_template.md` for larger decisions.

## Inputs the skill needs
- Required: baseline metric, affected population, expected change, time horizon
- Optional: confidence per input, costs of the initiative, comparable past results

## Output
- Low / base / high impact estimate
- Assumption log with sources and sensitivity
- Impact estimate or business case document

## Common traps
- Applying a lift to the whole user base when only a segment is affected
- Ignoring ramp-up time, cannibalization, or decay of the effect
- Using the A/B point estimate instead of the CI as the range
- Adding up overlapping initiatives as if their impacts were independent

## Learn mode

Only when the user asks to learn or practice this method ("learn", "teach me", "explain", "practice", "quiz me"); otherwise just do the work:
1. Explain the reasoning behind each step of the workflow above: why it exists and what goes wrong without it. Draw on this skill's reference files.
2. Walk through a small worked example with concrete numbers (invent a toy dataset if none is given, and say it is invented).
3. Ask 2-3 practice questions one at a time (case-style if the user is preparing for interviews); critique each answer against the workflow and the common traps, then show what a strong answer looks like.

Worked-example seed: a 2-point activation lift on 50,000 monthly signups worth $30 a month each: build a low / base / high annual range and name the most sensitive input.
