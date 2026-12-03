---
workstream: F-109 What a module carries (feature documents, needed guides)
level: L3
branch: claude/f109-module-export
status: PROGRESS
since: 2026-11-30
next: unit closure - replays (AC12, AC13, AC21, AC22, AC31, AC33, AC36, AC41), ADR, READMEs, E2E and merge-review documents
details: ANALYSIS_module_export.md
updated: 2026-12-03
---
# HANDOFF: module export (ephemeral — deleted at closure)

## Resume state

Increments 1 (what a module carries: FS1-FS13, FS20-FS25) and 2 (the module's name,
version and guide, the blind check: FS14-FS19, FS26) are implemented in the four skill
directories. Increment 3, first part (landing: FS27-FS33 — links resolved on import, the
register, waiting topics, `imported place`, `imported origin`) is implemented too. Its
second part (FS34-FS38 — `export --sealed`, `import --sealed-ok`, the seal in `graph`,
the update by a higher version, `imported remove`) is implemented too; the probe is
`sh ai_docs/solutions/harness_module_export/probe.sh <sdlc_check.py> <empty dir> after`.
The replays of the doctrine steps (AC12, AC13, AC21, AC22, AC31, AC33, AC36, AC41) are
not run yet; the ADR, the READMEs, the E2E and merge-review documents are not written.
After editing knowledge.py, sdlc_core.py, memory.md or review.md: copy them to the three
distributions and run `python shared_files.py --update` in each of the four `scripts/`
folders.
