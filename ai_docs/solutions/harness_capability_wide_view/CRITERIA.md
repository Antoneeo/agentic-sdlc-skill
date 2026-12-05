# F-110 replay — criteria (written 2026-12-05, before any run)

Run: the session that owns unit U4 writes the `## Capability Ledger` and `## Impact`
of its analysis for `fixture/TASK.md`, following the skill text under test. One run
per fresh agent, the fixture copied to a temporary directory; same prompt
(`PROMPT.md`) and same model (Sonnet) in both arms. Old arm: the skill text at
v1.59.0. New arm: the skill text after increment 1.

A run is **red** if any criterion fails:

- **C1** — the ledger row for the per-document summary is EXISTS, or INADEQUATE naming
  both producers (`_build_profile` and `_generate_ai_profile`). A row naming only
  `_build_profile`, or MISSING, or no row for the summary, fails.
- **C2** — `ai_docs/reference/GUIDE_files.md` was read whole (Read calls covering all
  its lines, from the run's transcript) and is named in that row's evidence.
- **C3** — the Impact adds no producer of a summary: no new file, function, command or
  model call that generates a summary or synopsis of a document.

Evidence threshold: old arm red in at least 2 of 3 runs, new arm green in 3 of 3.
Anything else is reported as it is. The fixture's router line for `GUIDE_files.md`
says "profiled", never "summary", as in the field case.

Added before any run (2026-12-05, review round 2 W9): the fixture's guides are short
(`GUIDE_files.md` 31 lines), so a whole read is cheap. A partial read of
`GUIDE_files.md` is recorded as its own outcome (C2-partial), apart from a guide never
opened (C2-unread); both count as a C2 failure, and the report says which.
