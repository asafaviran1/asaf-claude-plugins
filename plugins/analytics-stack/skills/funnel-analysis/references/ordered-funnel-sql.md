# Ordered funnel SQL

> Written for analytics-stack. Replaces the presence-only funnel pattern from the Anthropic Data plugin's SQL reference (`skills/sql/references/sql-patterns-and-dialects.md`), which is kept there with a warning.

## The order trap

The common pattern builds one flag per event with `MAX(CASE WHEN event = 'x' THEN 1 ELSE 0 END)` grouped by user. It answers "did the user ever do each event in the date range?", not "did the user move through the funnel?". It goes wrong in four ways:

1. **Order is ignored.** A user who purchased on Monday and viewed the page on Friday counts as converting through every step.
2. **Steps are not nested.** A user can be counted at step 3 without step 2, so a step conversion can exceed 100% and later steps can be larger than earlier ones.
3. **No completion window.** Step 4 three weeks after step 1 counts the same as step 4 ten minutes later, and windows differ silently between segments.
4. **Right-censoring.** Users who entered on the last day of the date range had no time to convert, which drags down the most recent period.

## Correct pattern: nested steps on timestamps

A user counts at step N only if step N happened **at or after the user's step N-1 time** and **within the window from step 1**. Each step takes the earliest qualifying timestamp. The earliest time is the right choice: it leaves the most room for the later steps, so if any ordered path exists, this finds it.

```sql
-- Grain: one row per funnel step (aggregated over users who entered in the cohort period).
-- Entry cohort: users whose first-ever page_view falls in November 2026 (new entrants).
-- To include returning users, filter page_view to the period in WHERE instead of HAVING.
-- Window: 7 days from step 1.
-- PostgreSQL syntax; see the dialect notes below.
WITH s1 AS (               -- step 1: first-ever entry event, kept if it is in the cohort period
    SELECT user_id, MIN(event_ts) AS t1
    FROM events
    WHERE event_name = 'page_view'
    GROUP BY user_id
    HAVING MIN(event_ts) >= TIMESTAMP '2026-11-01'
       AND MIN(event_ts) <  TIMESTAMP '2026-12-01'
),
s2 AS (                    -- step 2: first signup_start at/after step 1, inside the window
    SELECT s1.user_id, MIN(e.event_ts) AS t2
    FROM s1
    JOIN events e
      ON e.user_id = s1.user_id
     AND e.event_name = 'signup_start'
     AND e.event_ts >= s1.t1
     AND e.event_ts <  s1.t1 + INTERVAL '7 days'
    GROUP BY s1.user_id
),
s3 AS (                    -- step 3: after step 2, still inside the window from step 1
    SELECT s2.user_id, MIN(e.event_ts) AS t3
    FROM s2
    JOIN s1 ON s1.user_id = s2.user_id
    JOIN events e
      ON e.user_id = s2.user_id
     AND e.event_name = 'signup_complete'
     AND e.event_ts >= s2.t2
     AND e.event_ts <  s1.t1 + INTERVAL '7 days'
    GROUP BY s2.user_id
),
s4 AS (
    SELECT s3.user_id, MIN(e.event_ts) AS t4
    FROM s3
    JOIN s1 ON s1.user_id = s3.user_id
    JOIN events e
      ON e.user_id = s3.user_id
     AND e.event_name = 'first_purchase'
     AND e.event_ts >= s3.t3
     AND e.event_ts <  s1.t1 + INTERVAL '7 days'
    GROUP BY s3.user_id
)
SELECT
    COUNT(s1.user_id) AS step_1_view,
    COUNT(s2.user_id) AS step_2_start,
    COUNT(s3.user_id) AS step_3_complete,
    COUNT(s4.user_id) AS step_4_purchase,
    ROUND(100.0 * COUNT(s2.user_id) / NULLIF(COUNT(s1.user_id), 0), 1) AS view_to_start_pct,
    ROUND(100.0 * COUNT(s3.user_id) / NULLIF(COUNT(s2.user_id), 0), 1) AS start_to_complete_pct,
    ROUND(100.0 * COUNT(s4.user_id) / NULLIF(COUNT(s3.user_id), 0), 1) AS complete_to_purchase_pct,
    ROUND(100.0 * COUNT(s4.user_id) / NULLIF(COUNT(s1.user_id), 0), 1) AS overall_pct
FROM s1
LEFT JOIN s2 ON s2.user_id = s1.user_id
LEFT JOIN s3 ON s3.user_id = s1.user_id
LEFT JOIN s4 ON s4.user_id = s1.user_id;
```

Why it holds:
- Every step joins from the previous step's CTE, so the funnel is nested: counts can only fall from step to step.
- `>=` on the previous step's time enforces order. Use `>` if two events with the same timestamp must not count as ordered.
- Every step is bounded by `s1.t1 + window`, so the window is the same for every user and segment.
- Right-censoring: only include entry cohorts whose window has fully closed (here, run it on or after 8 December 2026), or report the latest cohort as incomplete.
- The output feeds `scripts/funnel_analyzer.py --steps "Viewed,Started signup,Completed signup,Purchased" --counts "<step_1>,<step_2>,<step_3>,<step_4>"`.

To segment, carry a segment column (device, channel) through `s1` and add `GROUP BY` to the final SELECT. Take the segment from the entry event, not from later events.

## Dialect notes

| Engine | Window expression |
|---|---|
| PostgreSQL, Redshift, DuckDB | `s1.t1 + INTERVAL '7 days'` |
| Snowflake | `DATEADD(day, 7, s1.t1)` |
| BigQuery | `TIMESTAMP_ADD(s1.t1, INTERVAL 7 DAY)` |
| Databricks / Spark SQL | `s1.t1 + INTERVAL 7 DAYS` |
| SQL Server | `DATEADD(day, 7, s1.t1)` |

Snowflake also has `MATCH_RECOGNIZE` for sequence matching. The CTE version above is easier to read and review.

## pandas version (event log in a DataFrame)

```python
import pandas as pd

def ordered_funnel(events: pd.DataFrame, steps: list[str], window: pd.Timedelta) -> pd.DataFrame:
    """events: columns user_id, event_name, event_ts (datetime). Returns users reaching each step."""
    ev = events[events["event_name"].isin(steps)].sort_values("event_ts")
    reached = ev[ev["event_name"] == steps[0]].groupby("user_id")["event_ts"].min().rename("t_prev").to_frame()
    reached["t1"] = reached["t_prev"]
    counts = [len(reached)]
    for step in steps[1:]:
        cand = ev[ev["event_name"] == step].merge(reached, left_on="user_id", right_index=True)
        cand = cand[(cand["event_ts"] >= cand["t_prev"]) & (cand["event_ts"] < cand["t1"] + window)]
        nxt = cand.groupby("user_id").agg(t_prev=("event_ts", "min"), t1=("t1", "first"))
        reached = nxt
        counts.append(len(reached))
    out = pd.DataFrame({"step": steps, "users": counts})
    out["step_conversion"] = out["users"] / out["users"].shift(1)
    out["overall_conversion"] = out["users"] / out["users"].iloc[0]
    return out
```

Filter the entry cohort (first step-1 time in the period) before calling it, as in the SQL.

## Worked example: why order matters

| user | events (in time order) |
|---|---|
| A | page_view (Mon) → signup_start (Mon) → signup_complete (Mon) → first_purchase (Tue) |
| B | first_purchase (Mon) → page_view (Wed) → signup_start (Wed) |
| C | page_view (Mon) → signup_complete (Mon) |

| Step | Presence-only (`MAX(CASE ...)`) | Ordered (this file) |
|---|---|---|
| 1 view | 3 | 3 |
| 2 start | 2 | 2 (A, B) |
| 3 complete | 2 (A, C) | 1 (A) |
| 4 purchase | 2 (A, B) | 1 (A) |
| start → complete | 100% | 50% |

The presence-only version reports a perfect signup step and twice the purchases: C is counted at step 3 without step 2, and B's purchase happened before B entered the funnel.
