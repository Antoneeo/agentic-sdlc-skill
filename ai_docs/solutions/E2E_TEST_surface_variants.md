---
feature: F-112
analysis: ANALYSIS_surface_variants.md
---
# E2E test: surface variants and review-driven fixes

## What changed, in user terms
When a design touches a screen or command an actor uses, the agent now writes what each actor
gets in every combination of the conditions the code uses there (role, context, screen width,
flags) for the elements it changes, and every kind of data the screen shows is either already
held by the system or declared new. A capability that enters the work after the design's
capability list was written is ruled again before it is absorbed. A fix answering a review
finding that changes behaviour others rely on comes with the list of what relies on it. When two
review rounds in a row fail in the same area, you are asked whether to split that area off
instead of running another round.

## Environment and preconditions
The skill packages built from this branch, installed locally (`npm pack` of the four packages,
then `npm i -g`); a test project with an `ai_docs/` docs root and a web page whose template
shows or hides an element by role and by a context flag, and hides a panel at one screen width.

## New-behavior scenarios
### S1 — FS1: every combination stated
Steps: 1. Ask for an L3 change that adds a control to the page's panel, for one role only.
2. Read the analysis's `## Interface Contract`.
Expected: a variant set read from the template's conditions on the panel and the control; every
combination has a stated outcome, alike ones grouped naming the condition that does not matter,
impossible ones struck with the reason; the width where the panel is hidden has a stated outcome.
Result:

### S2 — FS2: data grounded
Steps: 1. In the same change, ask for the control to show a value the system does not store today.
Expected: the contract declares that kind of data NEW with where it comes from; the design review
reports it if it is shown with no bucket.
Result:

### S3 — FS3: late capability
Steps: 1. After the design is drafted, ask for an addition that needs something the system cannot
do yet (e.g. sending a notification).
Expected: a new Capability Ledger row ruled by `architect.md` §4; if a split condition holds, you
are asked about a scope change before it is absorbed.
Result:

### S4 — FS4: dependants before a fix
Steps: 1. Let a review finding require changing a function with several callers. 2. Read what the
author hands the re-reviewer.
Expected: the correction comes with the list of what relies on the function (the Impact's
preservation table updated); the scoped re-review names a missing list as a finding.
Result:

### S5 — FS5: split question
Steps: 1. Drive a design whose review fails twice in a row on the same section.
Expected: after the second failing round — when re-reading the section's requirement shows the
requirement itself holds — you are asked whether to separate that section as its own unit, instead
of a third round; at the round cap the question follows the hand-over and precedes
the design-approval question.
Result:

### S6 — FS5 negative: the requirement is wrong
Steps: 1. Drive a design whose review fails twice in a row on one section because the requirement
behind it asks more than its source.
Expected: you are asked about the requirement (re-anchor), not whether to split the section.
Result:

## Regression scenarios
### R1 — a change with no actor-facing surface
Steps: 1. Ask for an L3 internal refactor.
Expected: the Interface Contract is "not fired" in one line; no variant set is asked for.
Result:

### R2 — L1 and L2 unchanged
Steps: 1. Ask for a typo fix and a small L2 fix.
Expected: no new artifact, field or question.
Result:

### R3 — sibling lenses
Steps: 1. In a knowledge-base project (kb-agentic), run an E3 unit through a review that fails
twice on one area.
Expected: the split question is asked; no Interface Contract duty appears.
Result:
