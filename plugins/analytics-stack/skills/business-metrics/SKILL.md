---
name: business-metrics
description: "Calculates and defines standard business and product metrics with every definition choice stated: SaaS MRR movements, ARR, logo and revenue churn, NRR, LTV, CAC, payback, quick ratio; e-commerce GMV, AOV, conversion, ROAS; product DAU/WAU/MAU, stickiness, activation, retention. Organizes them into a North Star / L1 health / L2 diagnostic hierarchy and grades them against benchmarks. Use for board or investor metrics, when teams disagree how churn, LTV, or CAC is calculated, choosing a North Star metric, setting up a metric set for a new product, benchmarking KPIs, or practicing metric questions. Not for codifying a definition as semantic-layer YAML (data-definitions), explaining why a metric moved (metric-movement-explainer), or building a retention matrix (cohort-analysis)."
---

# Business Metrics

> **Paths and outputs:** `scripts/`, `references/` and `assets/` paths in this skill are relative to this skill's own folder (the base directory shown when the skill loads), not to the working directory. Run scripts by their full path, e.g. `python3 "<skill-folder>/scripts/<script>.py" ...`, from any directory. Write generated files (CSVs, charts, reports) to `analysis-output/` in the working directory (create it if missing), never inside the plugin folder. Python packages: see the plugin's `requirements.txt`.

Standard metrics, standard definitions, every choice stated. Most metric fights are about undocumented definition choices.

## When to use
- Board, investor, or leadership metrics need defining and computing
- The team disagrees on how churn, LTV, or CAC is calculated
- Choosing a North Star and its supporting metrics for a product
- Benchmarking against industry standards

## Process
1. **Identify the model and period**: SaaS, e-commerce, marketplace, or consumer app; month, quarter, or TTM. The model decides which metrics apply (`references/metric_definitions.md`).
2. **Place metrics in the hierarchy**: one North Star (value-aligned, leading, actionable, understandable), L1 health metrics (acquisition, activation, engagement, retention, monetization, satisfaction), L2 diagnostics. See `references/product-metrics-hierarchy.md`.
3. **Validate the inputs**: expected row counts, complete periods, plausible dates, one currency, test accounts excluded.
4. **Compute** with `scripts/saas_metrics.py` (`--mrr` is always required unless `--demo`):
   - MRR movements, ARR, churn, NRR: `--mrr 500000 --new-mrr 40000 --expanded-mrr 25000 --contracted-mrr 5000 --churned-mrr 12000 --starting-customers 420 --churned-customers 18`
   - Add unit economics (LTV, LTV:CAC, payback): `--arpu 120 --gross-margin 0.8 --monthly-churn 0.02 --cac 1500`, or pass a precomputed `--ltv`
   - Add engagement (DAU/MAU stickiness): `--dau 12000 --mau 48000`; see every output with `--demo`
   - Quick ratio, e-commerce (GMV, AOV, conversion, ROAS), and product metrics (activation, N-day retention): SQL or pandas with the formulas in the references
5. **State definition choices**: logo vs. revenue churn, gross vs. net, start-of-period denominators, LTV method (simple vs. cohort-based) and lifetime cap, CAC scope (paid only vs. fully loaded), what "active" means.
6. **Benchmark**: grade against `references/metric_definitions.md`, adjusted for stage and segment (SMB vs. enterprise).
7. **Report**: `assets/metrics_report_template.md` with trends, benchmarks, 3-5 insights, and a definitions appendix. Codify agreed definitions with `data-definitions`.

Repo procedure: `references/calculator-procedure.md`.

## Inputs the skill needs
- Required: subscription or transaction data (customer ID, date, amount, status) or the aggregate inputs
- Optional: marketing and sales spend (CAC), targets, segments (plan, region, cohort), preferred definitions

## Output
- Metric values with stated definitions, organized by hierarchy level
- Benchmark grades and a metrics report with insights and a definitions appendix

## Common traps
- Simple LTV (ARPU / churn) with very low churn, giving absurd lifetimes; cap it or use cohorts
- Monthly churn on end-of-period customers instead of start-of-period
- CAC without sales salaries compared to fully loaded benchmarks
- Mixing logo churn and revenue churn in one sentence
- A North Star that is a vanity count (signups, page views) rather than delivered value

## Learn mode

Only when the user asks to learn or practice this method ("learn", "teach me", "explain", "practice", "quiz me"); otherwise just do the work:
1. Explain the reasoning behind each step of the workflow above: why it exists and what goes wrong without it. Draw on this skill's reference files.
2. Walk through a small worked example with concrete numbers (invent a toy dataset if none is given, and say it is invented).
3. Ask 2-3 practice questions one at a time (case-style if the user is preparing for interviews); critique each answer against the workflow and the common traps, then show what a strong answer looks like.

Worked-example seed: starting MRR $100K, new $10K, expansion $5K, contraction $2K, churned $4K: compute ending MRR and net revenue retention, then pick a North Star for the product.
