---
name: experiments
description: "Designs and reads out A/B tests. Design mode writes the hypothesis, picks one primary metric plus guardrails, sets the randomization unit and population, computes sample size, MDE, and duration, gives a feasibility verdict, and pre-registers decision rules. Readout mode checks sample ratio mismatch (SRM) first, then computes per-variant rates, absolute and relative lift with confidence intervals, significance, guardrails, novelty and peeking checks, and ends in ship / don't ship / extend. Use for \"how long should we run this test?\", \"how many users do we need?\", \"what's the smallest effect we can detect?\", \"did the variant win?\", \"is this significant?\", disputed test results, or practicing experiment questions. Not for general hypothesis tests outside a controlled experiment (statistical-analysis) or turning a lift into annual dollars (impact-quantification)."
---

# Experiments

> **Paths and outputs:** `scripts/`, `references/` and `assets/` paths in this skill are relative to this skill's own folder (the base directory shown when the skill loads), not to the working directory. Run scripts by their full path, e.g. `python3 "<skill-folder>/scripts/<script>.py" ...`, from any directory. Write generated files (CSVs, charts, reports) to `analysis-output/` in the working directory (create it if missing), never inside the plugin folder. Python packages: see the plugin's `requirements.txt`.

Most failed experiments were broken before launch; most bad ship decisions come from skipping the SRM check or peeking. One skill, two modes, same pre-registered plan.

## When to use
- Planning a test, sizing it, or deciding whether traffic is too low to A/B test at all
- A test ended and needs a ship / no-ship call, or results are disputed
- Results look positive but significance is unclear

## Process

**Design mode** (before launch)
1. **Hypothesis**: Because [evidence], we believe [change] for [population] will move [metric] by at least [MDE]. No evidence means deprioritize (section 1 of `references/experiment_design_guide.md`).
2. **Metrics**: exactly one primary metric, 2-4 guardrails (revenue, refunds, latency, unsubscribes), plus diagnostics; each as numerator / denominator. Flag ratio metrics whose analysis unit differs from the randomization unit.
3. **Unit and population**: user, session, or cluster randomization; trigger only users who can see the change; define exclusions.
4. **Size it**: `scripts/sample_size_calculator.py --baseline 0.04 --mde 0.05 --daily-traffic 20000` gives users per arm and days. Fixed deadline: `--days 14` returns the detectable MDE. Continuous metric: `--metric mean --baseline 52 --std 40`. More than two arms: `--variants 3`. Round up to full weeks.
5. **Feasibility**: if the detectable MDE exceeds any realistic lift or the duration passes ~6 weeks, redesign (more sensitive metric, triggering, CUPED, bigger change) or don't A/B test (section 7 of the guide).
6. **Pre-register and QA**: ship / don't-ship table, stopping policy (none, or sequential), at most 3 pre-specified segments, event QA, SRM monitoring, rollback plan. Fill `assets/experiment_plan_template.md` and get sign-off.

**Readout mode** (after the test)
7. **Analyze against the plan**, not against what looks good now.
8. **SRM first, then lift**: `scripts/ab_test_analyzer.py --control-n 5000 --control-conv 480 --treatment-n 5100 --treatment-conv 530 --split 0.5 --alpha 0.05` returns the SRM chi-square, per-variant rates, absolute and relative lift, 95% CI, z-test p-value. **If SRM fails (p < 0.01), stop**: assignment is broken and the results are invalid (`references/ab_test_design_guide.md`).
9. **Continuous and ratio metrics**: Welch's t-test on per-user values, bootstrap for skewed revenue, delta method when the analysis unit differs from the randomization unit (methods in `statistical-analysis`).
10. **Guardrails and validity**: same test per guardrail (a significant degradation blocks shipping); effect over time for novelty decay; full weeks; no peeking-based stop; post-hoc segment wins are hypotheses only.
11. **Decide and report**: ship / don't ship / extend with the absolute and relative lift and CI, expected annual impact as a range (`impact-quantification`), in `assets/ab_test_report_template.md`.

Repo procedures: `references/design-procedure.md`, `references/readout-procedure.md`.

## Inputs the skill needs
- Design: the change, the metric it should move, baseline (and std for continuous metrics), eligible daily traffic; optional minimum worthwhile lift, deadline, concurrent tests
- Readout: per-variant sample sizes and outcomes (or user-level data), the test plan; optional daily data, value per conversion

## Output
- Experiment plan with power, duration, and feasibility verdict; decision rules and QA checklist
- Readout: SRM result, per-variant metrics, lift with CI and p-value, guardrail table, decision with rationale and impact range

## Common traps
- Choosing the MDE from what traffic allows instead of what is worth shipping
- Clicks on the new feature as the primary metric (that's a diagnostic)
- Interpreting results despite an SRM failure; stopping at the first p < 0.05
- Including users who never saw the change, which dilutes the effect
- Reading "not significant" as "no effect" when the test was underpowered

## Learn mode

Only when the user asks to learn or practice this method ("learn", "teach me", "explain", "practice", "quiz me"); otherwise just do the work:
1. Explain the reasoning behind each step of the workflow above: why it exists and what goes wrong without it. Draw on this skill's reference files.
2. Walk through a small worked example with concrete numbers (invent a toy dataset if none is given, and say it is invented).
3. Ask 2-3 practice questions one at a time (case-style if the user is preparing for interviews); critique each answer against the workflow and the common traps, then show what a strong answer looks like.

Worked-example seed: baseline 4%, 20,000 eligible users a day, target 5% relative lift: size it; then read out 5,000/480 vs. 5,100/530 starting with the SRM check.
