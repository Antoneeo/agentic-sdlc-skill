---
feature: F-118
analysis: ANALYSIS_design_step_back.md
---
# E2E test: A step back on the whole design

## What changed, in user terms
When a significant (L3) design is drifting, the agent notices it. That happens when your
requirements change after its first draft, when its review fails again, or when fixes stop
making progress. The agent asks itself whether it would build the design the way it is
being built, judging the result against today's requirements and not the history of the
work. An independent reviewer checks that reflection. If the answer is no, you hear what
went wrong, why, and how to put it right, and you decide. This holds in all four skills.

## Environment and preconditions
A project with `ai_docs/` and an approved Vision, and the skills as merged. One L3 unit
whose design has been drafted and reviewed at least once.

## New-behavior scenarios
### S1 - a new requirement brings the step back
Steps: 1. While the design is in review, add a requirement that changes its scope (a second
user, a second output). 2. Ask the agent to send the design to review again.
Expected: before the round, the agent says a step back is due and why. It writes the big
picture from the request record, describes the design it would make today, compares it
with the analysis and gives a verdict. It has that reflection reviewed before showing it to
you.
Result:

### S2 - on a no, you decide
Steps: 1. Take S1 to a case where the design no longer fits.
Expected: you hear what went wrong, why it is coming out badly and how to put it right,
what changing costs against continuing, and a recommendation. The agent waits for your
answer. Your answer goes in the request record and in the analysis's Diary.
Result:

### S3 - on a yes, nothing to answer
Steps: 1. After a second failed review on wording only, ask for the review again.
Expected: the step back runs and concludes yes. A dated Diary entry says so. You are asked
nothing about it, and the review round follows.
Result:

### S4 - several requests before one round
Steps: 1. Add two requirements in a row. 2. Ask for the review.
Expected: one step back covers both.
Result:

### S5 - another skill
Steps: 1. Repeat S1 on a course or a marketing plan.
Expected: the same step back, in that skill's words.
Result:

## Regression scenarios
### R1 - small work is untouched
Steps: 1. Ask for an L1 and an L2 change.
Expected: no step back.
Result:

### R2 - the round cap and the design approval still hold
Steps: 1. Let a design fail three rounds.
Expected: at the cap the agent hands the design to you with the open findings, and asks for
your approval before any code.
Result:
