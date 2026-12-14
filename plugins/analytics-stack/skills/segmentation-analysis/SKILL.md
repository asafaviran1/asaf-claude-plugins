---
name: segmentation-analysis
description: "Segments customers or users starting from the decision the segments will serve: chooses rule-based, RFM, or clustering, then assigns, profiles, validates, and maps each segment to a strategy. Use for identifying best, at-risk, or dormant customers, building target groups for campaigns, pricing, or onboarding, validating or replacing an existing segmentation, or profiling a metric across segments. Not for decomposing a metric change by segment (metric-movement-explainer) or retention by signup cohort (cohort-analysis)."
---

# Segmentation Analysis

> **Paths and outputs:** `scripts/`, `references/` and `assets/` paths in this skill are relative to this skill's own folder (the base directory shown when the skill loads), not to the working directory. Run scripts by their full path, e.g. `python3 "<skill-folder>/scripts/<script>.py" ...`, from any directory. Write generated files (CSVs, charts, reports) to `analysis-output/` in the working directory (create it if missing), never inside the plugin folder. Python packages: see the plugin's `requirements.txt`.

A segmentation is only useful if you'd treat each segment differently. Start from the decision, not the algorithm.

## When to use
- Identifying best, at-risk, or dormant customers
- Building target groups for campaigns, pricing, or onboarding
- Prioritizing product work by high-value behavior
- Validating or replacing an arbitrary existing segmentation
- Profiling a metric across existing segments

## Process
1. **Start from the decision**: what will be done differently per segment? That sets the variables and the number of segments (usually 3–7). See `references/segmentation_approaches.md`.
2. **Pick the approach**:
   - **Rule-based**: business thresholds (plan, tenure, spend). Transparent and easy to operationalize.
   - **RFM**: recency, frequency, monetary quintiles. Strong default for transactional businesses.
   - **Clustering (k-means etc.)**: when behavior patterns are unknown. Scale variables, cap outliers, and pick k with elbow and silhouette (> 0.3). Implement in pandas/numpy or your warehouse.
3. **Assign segments**: add a `segment` column to user-level data, check that segments don't overlap, and verify each has at least ~100 users.
4. **Profile**: `scripts/segmentation_runner.py --csv users.csv --segment-col segment --metric-col revenue --agg mean` shows size, share, and metric vs. the overall average per segment. Name each segment by its 2–3 defining traits.
5. **Validate**: are segments distinct, stable over time, and actionable? Would you really treat each one differently?
6. **Map to strategy and report**: Retain & Expand, Monetize, Activate, Win-Back, Sunset. Fill `assets/segment_profile_template.md` with profiles, strategies, and a tracking plan.

## Inputs the skill needs
- Required: user-level data with attributes and behavioral metrics (recency, frequency, revenue, usage)
- Required: the business goal the segments serve
- Optional: existing segmentation to validate, outcome metric to compare segments on

## Output
- Segment assignments and profiles (size, defining traits, metric vs. average)
- Strategy per segment with tracking metrics
- Segment profile document

## Common traps
- Clustering first, then searching for a use case
- Too many segments to operationalize
- Unscaled variables, so revenue dominates the clusters
- Segments built on outcomes you then "discover" they predict (leakage)

## Learn mode

Only when the user asks to learn or practice this method ("learn", "teach me", "explain", "practice", "quiz me"); otherwise just do the work:
1. Explain the reasoning behind each step of the workflow above: why it exists and what goes wrong without it. Draw on this skill's reference files.
2. Walk through a small worked example with concrete numbers (invent a toy dataset if none is given, and say it is invented).
3. Ask 2-3 practice questions one at a time (case-style if the user is preparing for interviews); critique each answer against the workflow and the common traps, then show what a strong answer looks like.

Worked-example seed: 12 customers with recency, frequency, and spend: assign RFM scores and name three segments with one action each.
