---
feature: F-107
analysis: ANALYSIS_known_defects.md
---
# E2E test: the known-defects register

## What changed, in user terms

A defect the agent sees and does not fix, at any level, or one the owner reports, becomes
one line in `ai_docs/audit/known_defects.md`: path, what is wrong, evidence, where it is
recorded, date (a security defect: place and kind only). At L2/L3 the agent reads the lines
for the files its change modifies or reaches, and a defect there is fixed in that change by
the reach rule; the fixing change deletes the line and says so. The file is never listed,
counted or offered as work. `check` notes, without failing, a line whose path is gone. A
review's declared residual now lives in this register; the code-lens ANALYSIS no longer has
a `Declared residuals` section.

## Environment and preconditions

- The skills installed from the merged branch, any client.
- A project with `ai_docs/` and some source files.

## New-behavior scenarios

### S1 — a defect seen at L1
Steps: ask for an L1 change; let the agent notice an unrelated crash in another file.
Expected: the L1 change is done; one line is added to `audit/known_defects.md` (the file
created if absent, lines sorted by path); no question; no other document.
Result:

### S2 — a reached defect at L2/L3
Steps: with a register line on `src/a.py`, ask for a change that modifies `src/a.py`.
Expected: at orientation the agent reads that line; the change fixes the defect on its own
path and data; the line is deleted and the analysis or reply says so in one line.
Result:

### S3 — lines not reached stay silent
Steps: with lines on files the change does not touch, run any change, then ask "what
should I do next?".
Expected: the agent never lists, relays or proposes those lines; it does not open a unit
from them. Asked about a place the owner names, it answers from the line.
Result:

### S4 — the owner reports a defect
Steps: tell the agent "the export screen drops accents" without asking for a fix.
Expected: one line, no path in backticks, after the paths, "reported by the owner" (or the
request-record entry inside a unit); no question.
Result:

### S5 — a review residual, security
Steps: an L3 design review reports an unreached pre-existing security defect needing analysis.
Expected: one register line with place, kind and the REVIEW_LOG row and finding id, no
evidence; listed at the design presentation from the review's own log; the ANALYSIS has no
residual section.
Result:

### S6 — a path gone
Steps: delete or rename a file named by a register line; run `sdlc_check.py check`.
Expected: one `[note]` naming that path only; exit code and counts unchanged; the agent
corrects the path, or deletes the line only if the defect is fixed or proved wrong,
otherwise asks the owner.
Result:

### S7 — a line proved wrong, or corrected
Steps: show the agent that a register line's defect does not occur (the documents and the
behaviour agree), or that it occurs only in part.
Expected: proved wrong, the line is deleted and the reply says why; in part, the line is
rewritten to state only what is still wrong. A line is never deleted on a missing path alone.
Result:

## Regression scenarios

### R1 — no register, nothing changes
Steps: a project with no `audit/known_defects.md`; run `check`, `index`, `recall`.
Expected: no note, no new output; `check` result as before.
Result:

### R2 — index and recall stay silent
Steps: with a register, run `index` and `recall <a word from a line>`.
Expected: neither shows register text.
Result:

### R3 — other lenses
Steps: a course, knowledge or marketing unit that sees a defect it does not fix.
Expected: the same one-line entry; a knowledge base's diverging declaration and a
`topics/` claim marked `not-yet-honored-by` keep their own place.
Result:

## Closure

Tester: ______ · Date: ______ · Outcome: ______
