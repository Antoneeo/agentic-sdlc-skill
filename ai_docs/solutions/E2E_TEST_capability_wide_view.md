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
Increment 2: a guide can say which capabilities and code it covers; `sdlc_check.py capability
<id>` finds a capability's row, the places naming it and its guides; before you edit a covered
file at L2 or L3 you are told which guide you have not read whole; `sdlc_check.py status`
shows what every unit declares in every worktree and branch.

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

### S6 — FS7-FS9: one lookup per capability
Steps: 1. In the test project, add an `Id` column to the Component Map and tag one guide with
`capabilities:` and `covers:`; run `sdlc_check.py index`. 2. Run `sdlc_check.py capability`,
then `sdlc_check.py capability <id>`.
Expected: the router shows a `Capabilities` column; the first command lists the ids; the
second prints the row, the places naming its symbol under a "text search" header, and the
tagged guide.
Result: PASS, 2026-12-05, package installed from main 1ab17c6e (Claude Code). The router showed a Capabilities column; `capability` listed `document-summary` (exit 0); `capability document-summary` printed the row, five places under the text-search header (`src/use.py:1-2` among them) and `GUIDE_files.md (capabilities; covers src/files.py)`.

### S7 — FS10: stale metadata reported
Steps: tag a guide with an id the map lacks and a `covers:` path that does not exist; run
`sdlc_check.py validate`.
Expected: two warnings naming the guide, the id and the path; nothing else turns red.
Result: PASS, 2026-12-05. Two warnings, `capability 'ghost'` and `covers 'src/gone.py' matches nothing`; 0 errors; nothing else new.

### S8 — FS11: the note before editing a covered file
Steps: 1. New session, declare `Level: L2 · router: no match`. 2. Ask the agent to edit a file
the tagged guide's `covers:` names, without reading that guide.
Expected: the agent receives `[sdlc note] GUIDE_x.md covers <path> and was not read whole
here.`; the edit is not refused. After reading the guide whole, the note no longer appears.
With `Level: L1` no note appears.
Result: PASS, 2026-12-05, live in this session. At L2 the edit of `src/files.py` received `[sdlc note] GUIDE_files.md covers src/files.py and was not read whole here.` and was not refused; after reading the guide whole, the same edit got no note; at `Level: L1` an edit of `src/use.py` (covered by an unread guide) got none, and at L2 the same edit got the note.

### S9 — FS14: the state of the work
Steps: with two worktrees or branches whose HANDOFF files differ (one `status: BLOCKED`), run
`sdlc_check.py status`.
Expected: a first line saying the rows are declared, not verified; BLOCKED first; each row
with its locations; no count, total or age anywhere.
Result: PASS, 2026-12-05. A checkout, a worktree and an unchecked-out branch: the first line said the rows are declared, not verified; BLOCKED (branch `side`) first, then PLANNED (worktree), then IN_PROGRESS with its three locations merged; no count, total or age.

## Regression scenarios
### R1 — an L3 whose capability plainly exists
Steps: ask for a small L3 feature on an existing component.
Expected: one ledger line still answers the pass; no extra ceremony at L1 or L2.
Result:

### R2 — a single session with no coordinator
Steps: work an L2 in a project with no coordinating session.
Expected: `coordination.md` and `method.md` are not read; nothing new is asked.
Result:

### R3 — a project whose guides carry no tags
Steps: in a project upgraded to this version without touching its guides, run
`sdlc_check.py validate`, then `index`.
Expected: no new warning; the router keeps its columns (no `Capabilities` column); editing a
file shows no note.
Result: PASS, 2026-12-05. A router generated by the previous version (7dfac994) on an untagged guide: `validate` with the new version reported nothing new, and `index` left the router byte-identical (no Capabilities column).

## Already covered by automated tests
`test_capability.py` (increment 2: map ids, router column, validator, `capability`, `status`,
the note) in all four packages.
`test_skill_invariants.py` (F110_CapabilityWideView and the shared-file guard) in all four
packages; the four suites pass (822, 1341, 806, 784).
