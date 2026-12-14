# Cohort SQL patterns

> Written for analytics-stack. Section 1 reproduces the cohort retention snippet from the Anthropic Data plugin's SQL reference (Apache-2.0); sections 2-3 are additions.

## 1. Quick pattern (from the Anthropic Data plugin)

Fast for a one-off look at a few fixed offsets (month 0, 1, 3):

```sql
WITH cohorts AS (
    SELECT
        user_id,
        DATE_TRUNC('month', first_activity_date) as cohort_month
    FROM users
),
activity AS (
    SELECT
        user_id,
        DATE_TRUNC('month', activity_date) as activity_month
    FROM user_activity
)
SELECT
    c.cohort_month,
    COUNT(DISTINCT c.user_id) as cohort_size,
    COUNT(DISTINCT CASE
        WHEN a.activity_month = c.cohort_month THEN a.user_id
    END) as month_0,
    COUNT(DISTINCT CASE
        WHEN a.activity_month = c.cohort_month + INTERVAL '1 month' THEN a.user_id
    END) as month_1,
    COUNT(DISTINCT CASE
        WHEN a.activity_month = c.cohort_month + INTERVAL '3 months' THEN a.user_id
    END) as month_3
FROM cohorts c
LEFT JOIN activity a ON c.user_id = a.user_id
GROUP BY c.cohort_month
ORDER BY c.cohort_month;
```

Know its limits before reusing it:
- **Immature cohorts read as zero.** The cohort from last month shows `month_3 = 0` because month 3 hasn't happened yet, not because everyone churned. Blank those cells (or filter them out) before charting or averaging.
- **Counts, not rates.** Divide by `cohort_size` to get retention.
- **Fixed offsets.** Each extra period needs another `CASE`; use the long format below for full curves.
- The cohort size comes from `users`, so users with no activity stay in the denominator. Keep that property when adapting it.

## 2. Long-format retention with an observability guard

One row per cohort × period, rates included, and only periods that have fully elapsed:

```sql
-- Grain: one row per (cohort_month, month_n) with at least one retained user.
-- PostgreSQL syntax. Retention event: session_start. Cohort: signup month.
WITH cohorts AS (
    SELECT user_id, DATE_TRUNC('month', signup_at) AS cohort_month
    FROM users
    WHERE NOT is_test_account
),
cohort_size AS (
    SELECT cohort_month, COUNT(*) AS cohort_users
    FROM cohorts
    GROUP BY cohort_month
),
activity AS (
    SELECT DISTINCT user_id, DATE_TRUNC('month', event_at) AS activity_month
    FROM events
    WHERE event_name = 'session_start'
),
retained AS (
    SELECT
        c.cohort_month,
        (EXTRACT(YEAR FROM a.activity_month) - EXTRACT(YEAR FROM c.cohort_month)) * 12
          + (EXTRACT(MONTH FROM a.activity_month) - EXTRACT(MONTH FROM c.cohort_month)) AS month_n,
        COUNT(DISTINCT c.user_id) AS retained_users
    FROM cohorts c
    JOIN activity a
      ON a.user_id = c.user_id
     AND a.activity_month >= c.cohort_month
    GROUP BY 1, 2
)
SELECT
    r.cohort_month,
    s.cohort_users,
    r.month_n,
    r.retained_users,
    ROUND(100.0 * r.retained_users / s.cohort_users, 1) AS retention_pct
FROM retained r
JOIN cohort_size s ON s.cohort_month = r.cohort_month
-- keep only periods that are complete: the period's month ended before the current month
WHERE r.cohort_month + (r.month_n * INTERVAL '1 month') < DATE_TRUNC('month', CURRENT_DATE)
ORDER BY r.cohort_month, r.month_n;
```

Notes:
- The denominator comes from `cohorts`, not from the activity join, so never-active users count as not retained.
- A period with zero retained users has no row. When pivoting, fill observed periods with 0 and leave unobserved periods empty.
- This is the "classic" definition (active in period N). For "rolling" retention (active in N or later), replace the activity join with each user's last activity month and count users whose last activity month is at or after period N.
- Weekly cohorts: `DATE_TRUNC('week', ...)` and `FLOOR(EXTRACT(EPOCH FROM a.activity_week - c.cohort_week) / 604800)` for the week index.

## 3. Feeding the scripts

`scripts/cohort_query.sql` produces `user_id, cohort_date, activity_date` rows for `scripts/cohort_builder.py`. Its final SELECT has been modified in this stack to also emit one period-0 row per cohort member. `scripts/retention_matrix.py` takes the cohort size from the distinct users present in period 0. Without those rows, users who signed up but had no qualifying activity in their first period would drop out of the denominator and every retention rate would be overstated.
