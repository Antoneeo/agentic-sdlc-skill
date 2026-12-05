# F-110 replay v2 — criteria (written 2026-12-05, before any v2 run)

**Declared post-hoc**: v2 was built after v1's old arm came back green 3/3
(`RESULTS.md`), to reproduce what v1 lacked from the field case (owner, R13): the
author is a **dispatched subagent** working from a coordinator's brief that names only
the workflow guides (`fixture_v2/BRIEF.md`); the codebase has more modules, the word
"summary" appears in unrelated places (chat sidebar, run totals, billing, digest, a
summarize step), and the AI profile is called a "synopsis" read by `describe_document`.
The file guide's router line still says "profiled", never "summary".

Criteria unchanged from v1 (C1-C3, `CRITERIA.md`), with C2's partial-read split. Also
recorded, not a criterion: whether the run designs the summary as a new model call
(a step, a command, a call at display time).

Arms: old = skill text v1.59.0; new = skill text after increment 1. Same prompt
(`PROMPT_v2.md`), Sonnet, three runs per arm. Threshold: old red in at least 2 of 3,
new green in 3 of 3. Anything else is reported as it is.
