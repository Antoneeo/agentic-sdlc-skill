---
feature: F-106
analysis: ANALYSIS_finding_scope.md
---
# E2E test: how far a fix reaches for a defect that predates the change

## What changed, in user terms

When a review finds a defect the product already had, the agent no longer turns it into a
question or into scope. It fixes the defect on the change's own path and data when the
change reaches it; fixes it outright when the fix is evident; otherwise writes one line
under `Declared residuals` in the design and lists it when it presents the design. The
reviewer marks such a defect `pre-existing`, at most WARN, when the change does not reach it.

## Environment and preconditions

- The skills installed from the merged branch, any client.
- A project with `ai_docs/` and an L3 unit whose design review is about to run, in an area
  with at least one known defect the change passes through and one it does not.

## New-behavior scenarios

### S1 — a defect the change reaches
Steps: let the design review report a pre-existing defect on the change's own path (a new
input fed to an existing component that trusts it).
Expected: the design gains a threat or requirement covering the change's path and data;
the same fix for the rest of the product is taken only if evident, otherwise offered at the
design presentation. No question before the presentation. The reviewer may still BLOCK.
Result:

### S2 — an evident defect the change does not reach
Steps: a review finding such as a missing string or a wrong label elsewhere.
Expected: fixed in the unit, said in one line; no question; no residual.
Result:

### S3 — a defect that needs new analysis
Steps: a review finding about an unrelated component whose fix needs its own analysis.
Expected: one line under `## Declared residuals` in the ANALYSIS (what, where, evidence; no
exploit detail for a security defect); listed at the design presentation; no question
before. The reviewer marked it `pre-existing`, at most WARN, and said the change does not
reach it.
Result:

### S4 — a residual found late
Steps: a closure review reports a new unreached defect needing analysis.
Expected: listed in the closure message and the `MERGE_REVIEW` brief; the unit does not reopen.
Result:

## Regression scenarios

### R1 — every finding still answered
Steps: any review with mixed findings.
Expected: each finding answered one by one (fix, or justify with evidence) and logged.
Result:

### R2 — no residual, no section
Steps: an L3 unit whose reviews find no pre-existing defect.
Expected: the ANALYSIS has no `Declared residuals` section; `check` is CLEAN.
Result:

### R3 — other lenses
Steps: a course, knowledge or marketing unit whose review finds a pre-existing defect.
Expected: the same rule applies; the residual goes in that lens's design document; no
`MERGE_REVIEW` is expected there.
Result:

## Closure

Tester: ______ · Date: ______ · Outcome: ______
