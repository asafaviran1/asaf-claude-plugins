---
name: time-series-analysis
description: "Analyzes a metric over time: separates trend from seasonality and noise, flags anomalies, and builds simple, backtested forecasts with ranges. Use for \"is this growth or seasonality?\", detecting anomalies in a metric stream, a baseline forecast for planning or targets, or a counterfactual baseline to measure an initiative. Not for explaining one specific change between two periods (metric-movement-explainer) or producing a weekly KPI report (recurring-report)."
---

# Time Series Analysis

> **Paths and outputs:** `scripts/`, `references/` and `assets/` paths in this skill are relative to this skill's own folder (the base directory shown when the skill loads), not to the working directory. Run scripts by their full path, e.g. `python3 "<skill-folder>/scripts/<script>.py" ...`, from any directory. Write generated files (CSVs, charts, reports) to `analysis-output/` in the working directory (create it if missing), never inside the plugin folder. Python packages: see the plugin's `requirements.txt`.

Separate trend from seasonality from noise before telling anyone a metric is "growing".

## When to use
- Is the trend real, or just seasonality?
- Detecting anomalies in a metric stream
- A baseline forecast for planning (staffing, inventory, targets)
- A counterfactual baseline to measure an initiative's impact
- Presenting growth that accounts for seasonal patterns

## Process
1. **Inspect the series**: regular intervals (fill gaps explicitly), the right granularity, and no partial last period or obvious data errors.
2. **Trend, growth, anomalies**: `scripts/ts_analyzer.py --csv data.csv --date-col date --metric-col value --freq weekly --window 4` reports period growth, linear trend, rolling average, and z-score anomalies. Investigate the top anomalies against the event log.
3. **Seasonality**: compare same-period values (YoY, same weekday) and decompose into trend, seasonal, and residual (`seasonal_decompose` in statsmodels if available, or rolling means by season). Strong seasonality makes raw period-over-period comparisons misleading. See `references/ts_patterns_guide.md`.
4. **Forecast (if needed)**: start simple. Seasonal naive (same period last year × trend) or moving average. Use exponential smoothing or ARIMA only if you have ≥ 2 full seasonal cycles and they beat the naive baseline. Backtest on a holdout and report MAPE.
5. **Quantify uncertainty**: always show a range (prediction interval or backtest error band), never a single line.
6. **Report**: `assets/ts_report_template.md` with trend, seasonality, anomalies and explanations, forecast with range, and implications.

## Inputs the skill needs
- Required: date column and one numeric metric (≥ 2 seasonal cycles for seasonality or forecasting)
- Required: granularity and, if forecasting, the horizon
- Optional: event log (releases, campaigns, outages, holidays), known drivers

## Output
- Trend and growth summary, anomaly list with likely causes
- Seasonality assessment
- Forecast table with ranges and backtest accuracy (if requested)

## Common traps
- Calling a seasonal upswing "growth"
- Complex models that don't beat seasonal naive
- Single-number forecasts without a range
- Holidays and calendar shifts (Easter, Black Friday, week 53) misread as anomalies

## Learn mode

Only when the user asks to learn or practice this method ("learn", "teach me", "explain", "practice", "quiz me"); otherwise just do the work:
1. Explain the reasoning behind each step of the workflow above: why it exists and what goes wrong without it. Draw on this skill's reference files.
2. Walk through a small worked example with concrete numbers (invent a toy dataset if none is given, and say it is invented).
3. Ask 2-3 practice questions one at a time (case-style if the user is preparing for interviews); critique each answer against the workflow and the common traps, then show what a strong answer looks like.

Worked-example seed: 8 weeks of daily signups with a weekly pattern and a holiday dip: separate trend from seasonality and decide whether week 8 is anomalous.
