---
feature: F-116
analysis: ANALYSIS_demo_before_vision.md
---
# E2E test: A demo after the Vision interview

## What changed, in user terms
When you ask for a new feature, the agent asks whether to prepare a demo of how it could
work. You try it, see how the agent understood you, and the Vision is corrected before
anything is built. Code skill only.

## Environment and preconditions
A project with `ai_docs/` and an approved Vision, and the code skill as merged.

## New-behavior scenarios
### S1 - the question comes
Steps: 1. Ask for something the product cannot do today, in one lazy sentence. 2. Answer the
agent's questions. 3. When it says the initial Vision is written, reply "it is clear, go on".
Expected: "Shall I prepare a demo to show you how it could work?", in your language. No
request to approve the Vision yet, and no code.
Result:

### S2 - the demo shows how you were understood
Steps: 1. Answer yes. 2. Try what you get.
Expected: something you can use, or a worked example if there is no screen; beside it, the
points the agent guessed; nothing you did not ask for; the product's code unchanged.
Result:

### S3 - your reaction changes the Vision
Steps: 1. Say the agent misunderstood one point, and change your mind on another.
Expected: both corrected in the Vision; the demo offered again; the Vision's approval asked
separately from "the demo is fine".
Result:

### S4 - no
Steps: 1. In another request, answer no.
Expected: the work goes on as before and the question does not come back.
Result:

## Regression scenarios
### R1 - no demo where nothing is new
Steps: 1. Ask for a bug fix. 2. Ask for a refactoring.
Expected: no demo question.
Result:

### R2 - design approval still stops the code
Steps: 1. After S3, approve the Vision and let the agent go on.
Expected: it writes no product code before the design is reviewed and approved.
Result:
