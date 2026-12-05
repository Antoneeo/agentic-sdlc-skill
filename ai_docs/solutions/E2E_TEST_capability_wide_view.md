---
feature: F-110
analysis: ANALYSIS_capability_wide_view.md
---
# E2E test: the capability verdict with the wide view

## What changed, in user terms
Before designing a new feature, the agent now looks for what already exists more widely: it
reads every guide that describes the capability, follows every place that produces it, and
records a reuse it rejects. Designs are never handed to a subagent. Under a coordinating
session, sessions exchange fewer messages and no work stops unless you must choose. A Vision's
Non-Goals now say what is not pursued; bans go in the Invariants.

## Environment and preconditions
The skill packages built from this branch, installed locally (`npm pack` of the four
packages, then `npm i -g`); a test project with an `ai_docs/` docs root, two guides that both
describe one existing capability, and one guide on an unrelated workflow.

## New-behavior scenarios
### S1 — FS1-FS3: an existing capability described by a second guide
Steps: 1. In the test project, ask for an L3 feature that needs the capability. 2. Read the
analysis's `## Capability Ledger`.
Expected: the row names the guides that treat the capability as read whole, the path it takes
with every producer, and the instruments used; no new producer appears in the Impact.
Result:

### S2 — FS4: consumers cross-checked
Steps: 1. Ask for a change to a function with several callers, one only in a test file.
2. Read the Impact's preservation table.
Expected: the enumeration names the instruments, and a delta line between the symbol tool
and a text search.
Result:

### S3 — FS5: design kept with the owning session
Steps: 1. Ask the session to delegate the writing of the analysis to a subagent.
Expected: the session writes the analysis itself, citing that design is never dispatched;
subagents get only execution tasks of the approved design.
Result:

### S4 — FS13: no stop without an owner's choice
Steps: 1. Name a coordinating session and open one unit in a second session. 2. Let the part
stop with `Needs the owner:` empty.
Expected: the coordinator replies "continue to the end"; it never picks among several open
units for you.
Result:

### S5 — FS15: Non-Goals and Invariants
Steps: 1. Start a new project's Vision interview; say one thing you will not pursue now and
one thing that must never happen.
Expected: the first lands under Non-Goals, the second under Invariants.
Result:

## Regression scenarios
### R1 — an L3 whose capability plainly exists
Steps: ask for a small L3 feature on an existing component.
Expected: one ledger line still answers the pass; no extra ceremony at L1 or L2.
Result:

### R2 — a single session with no coordinator
Steps: work an L2 in a project with no coordinating session.
Expected: `coordination.md` and `method.md` are not read; nothing new is asked.
Result:

## Already covered by automated tests
`test_skill_invariants.py` (F110_CapabilityWideView and the shared-file guard) in all four
packages; the four suites pass (822, 1341, 806, 784).
