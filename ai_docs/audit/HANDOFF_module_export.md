---
workstream: F-109 What a module carries (feature documents, needed guides)
level: L3
branch: claude/f109-module-export
status: PROGRESS
since: 2026-11-30
next: increment 2 (the module's name and guide, the blind check): RED tests, then FS14-FS19 and FS26
details: ANALYSIS_module_export.md
updated: 2026-12-02
---
# HANDOFF: module export (ephemeral — deleted at closure)

## Resume state

Increment 1 (what a module carries: FS1-FS13, FS20-FS25) is implemented in the four skill
directories, reviewed and committed on the branch, not pushed. Increments 2 and 3 are not
started: the probe's `after` mode keeps 20 assertions red for them
(`sh ai_docs/solutions/harness_module_export/probe.sh <sdlc_check.py> <empty dir> after`).
The replays of the doctrine steps (AC12, AC13, AC31, AC33) are not run yet. After editing
knowledge.py or sdlc_core.py: copy them to the three distributions and run
`python shared_files.py --update` in each of the four `scripts/` folders.
