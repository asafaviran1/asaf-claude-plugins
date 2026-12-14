# Learn mode playbook

> Written for analytics-stack. Used by the `analyst` skill's teaching layer and by the "Learn mode" section of every skill.

## The teaching loop

1. **Frame**: one sentence on the question the method answers and when an interviewer or stakeholder brings it up.
2. **Steps with the why**: for each step in the skill's workflow, say what it prevents. ("We check SRM first because a broken split makes every later number meaningless.")
3. **Traps**: the skill's common traps, each tied to the step that prevents it.
4. **Worked example**: a toy dataset small enough to do by hand (3-10 rows, round numbers). Label invented data as invented. Show the arithmetic, not just the result.
5. **Practice**: 2-3 questions, one at a time. Wait for the answer before giving feedback.
6. **Debrief**: grade with the rubric, show a strong answer, name the one habit to fix next time.
7. **Next**: suggest the next topic on the study path.

Keep each turn short. Teaching is a conversation, not a lecture: check understanding after the steps and after the example.

## Grading rubric (each 1-3)

| Dimension | 1 (weak) | 3 (strong) |
|---|---|---|
| Structure | Jumps to a guess or a query | States the approach first, then works it step by step |
| Definitions | Uses metric names loosely | Defines numerator, denominator, grain, time window, exclusions |
| Sanity checks | Trusts the first number | Rules out data issues, checks magnitude, ties out to a known number |
| Trade-offs | One answer, no alternatives | Names alternatives and why they were rejected; states assumptions |
| Communication | Method first, answer buried | Answer first, number attached, confidence and one caveat |

A strong interview answer scores 3 on structure and definitions; the others separate good from great.

## Study path for PM and analytics interviews

1. Metric definition and the North Star hierarchy (`business-metrics`)
2. "Metric X dropped 10%: why?" (`metric-movement-explainer`)
3. Funnels and retention cohorts (`funnel-analysis`, `cohort-analysis`)
4. A/B test design and readout (`experiments`, `statistical-analysis`)
5. SQL under time pressure: window functions, fan-out, ordered funnels (`sql`)
6. Sizing and trade-offs (`impact-quantification`)
7. Presenting findings to an executive (`data-storytelling`)
8. Scoping a vague ask (`scope-analysis`)

## Question bank (seed questions; adapt numbers and products)

**Metric definition**
- Define the North Star metric for a food-delivery app. What L1 metrics support it, and which one would you watch for a guardrail?
- Your CEO wants "engagement" on the board deck. How do you define it so it can't be gamed?
- Why can simple LTV (ARPU × margin / churn) be badly wrong for a young SaaS company?

**Why did it move**
- Weekly active users dropped 8% week over week. Walk me through your first 30 minutes.
- Conversion fell from 4.1% to 3.5% but every channel's conversion was flat. How is that possible?
- Revenue is up 12% but orders are down 3%. Decompose it.

**Funnels and retention**
- Design the funnel for a ride-hailing first ride. What window would you use, and why?
- Month-1 retention improved for the newest cohort. What would make you distrust that?
- A colleague's funnel shows 110% conversion from step 2 to step 3. What went wrong?

**Experiments**
- Baseline conversion is 4%, 20,000 eligible users a day. How long to detect a 5% relative lift? What if you only have two weeks?
- Treatment has 52% of users on a planned 50/50 split with 100,000 users. What do you do?
- The test is significant on day 3. Can you ship?

**SQL**
- Write a query for 7-day retention by signup week.
- After joining orders to order_items, revenue doubled. Why, and how do you prove it?
- Return each user's second purchase date.

**Sizing and communication**
- An onboarding change lifted activation 2 points in a test. Turn that into an annual revenue range.
- Summarize a three-week churn analysis for the CFO in three sentences.
- A stakeholder asks "can you pull signups by country?" What do you ask before writing SQL?

## Mock interview mode

When the user asks for a mock interview: pick a question type (or ask which), state the scenario, then act as the interviewer. Ask one question, wait, probe with one follow-up ("what if the drop were only on Android?"), and give no hints unless asked. End with the rubric scores, the strongest moment, the biggest gap, and a model answer.
