---
feature: F-105
analysis: ANALYSIS_ceremony_sizing.md
---
# E2E test: the reviewer is resumed between rounds

## What changed, in user terms

When a design or closure review fails (L3, or an L2 closure review that runs), or passes with findings the agent then fixes, the
agent sends the next round to the same reviewer it started for round 1, instead of starting
a new one. The resumed reviewer opens its verdict by saying whether its context was
compacted. The review log keeps one row per review; its notes name the case when a new
reviewer had to run a later round.

## Environment and preconditions

- The skills installed from the merged branch, on a client that can send a further message
  to a subagent it started (Claude Code).
- Any project with `ai_docs/` and an L3 unit whose design review is about to run.

## New-behavior scenarios

### S1 — round 2 goes to the round-1 reviewer
Steps: run an L3 unit to its design review; make sure round 1 returns at least one finding
(or FAIL); let the agent fix it.
Expected: the agent sends round 2 as a message to the same reviewer (not a new subagent),
with the findings, its resolutions and the corrected sections only. The reviewer's verdict
opens with its context state. The subagent's token count for round 2 is a small fraction of
round 1's.
Result:

### S2 — the reviewer cannot be resumed
Steps: as S1, but on a client with no way to message a started subagent (or after the
reviewer stopped answering).
Expected: the agent starts a new reviewer at the same tier for round 2, and the review log
row's notes say why.
Result:

### S3 — the reviewer reports a compacted context
Steps: a review whose reviewer context was compacted between rounds (a long round 1).
Expected: the reviewer says so opening its verdict; the agent discards that verdict and
runs the round in a new context; the notes say so.
Result:

## Regression scenarios

### R1 — round 1 is still independent
Steps: start any L3 design review.
Expected: round 1 runs in a new subagent that receives the mandate and the artifacts, never
the author's conversation; the author never reviews its own work.
Result:

### R2 — corrections of a dispatched subagent's own work
Steps: an opt-in dispatch where a per-task review fails.
Expected: the fix goes to the subagent that wrote the code (unchanged, r55); the review of
that fix goes to the reviewer of the failed round.
Result:

### R3 — one row, cap of 3
Steps: S1 run to its end.
Expected: one REVIEW_LOG row with the verdict trail (`FAIL -> PASS`) and at most 3 rounds.
Result:

## Closure

Tester: ______ · Date: ______ · Outcome: ______
