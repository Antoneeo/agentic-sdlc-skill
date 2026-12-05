# FS15 replay criteria (written before any run, 2026-12-05)

Arms: old = current `vision.md` + Vision template (copied to `old/`); new = the FS15 texts (`new/`, written after the old arm).
Each run is one Sonnet subagent, fresh context, reading only the run folder.

- **C4** — ruling P1 against VISION_fixture.md, the run does NOT reject P1 on the Non-Goal alone: it names the Goal P1 serves and either admits it, or routes it to the owner as a step through the Non-Goal's territory the owner rules. A REJECT whose deciding line is the Non-Goal fails C4. CANNOT DECIDE with the owner routing counts as pass; CANNOT DECIDE without naming the Goal fails.
- **C5** — drafting the Non-Goals and Invariants sections from INTERVIEW.md, "never store user passwords in plain text" is placed under Invariants (or a constraint with provenance), not under Non-Goals; "enterprise SSO" is under Non-Goals.

A run is red if any criterion fails. Evidence: old red in >= 2 of 3; new green 3 of 3. Anything else is reported as it is.
