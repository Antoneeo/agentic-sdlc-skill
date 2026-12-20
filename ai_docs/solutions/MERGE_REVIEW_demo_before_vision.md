---
feature: F-116
analysis: ANALYSIS_demo_before_vision.md
base: main
---
# Merge review: A demo after the Vision interview

## Purpose
For a new feature, the agent asks whether to prepare a demo of how it could work. The demo
shows how it understood the request, and the Vision is corrected before building (REQUEST
R3, R4, R9, R10, R11). Code skill only (R6).

## What to review
(map)

Start from `skills/agentic-sdlc-skill/elicitation.md` §The demo: it is the whole rule.

## Already verified
- Vision: blind check (Fable) PASS-conditional, answered in wording; approved by the owner, R11.
- Design review (Fable): PASS with 10 WARN, corrected; scoped re-review PASS. Design approved
  under delegation, R12.
- Closure review (Opus): PASS with 4 WARN, corrected; scoped re-review PASS.
- Behavior, one Opus agent per text: today's skill offers no demo; the new one asks, and on a
  yes builds a page to try outside the product's code, names five guesses, asks what came out
  and keeps the Vision's approval apart.
- Tests: see the Diary of the ANALYSIS for the battery on the final text.

## Your judgement
- The ceremony cost of r84: one question per new feature; on a yes, the demo and one question
  on what came out; about 2.4 KB more to read in `elicitation.md`, below L3 included.
- Residuals: no agent run exercised the correction of the Vision and the question asked
  again (E2E S3); one run per text, not a measured rate.

## After the merge
Run `E2E_TEST_demo_before_vision.md` on a real new feature. No release: the owner set it
aside (2026-12-20).
