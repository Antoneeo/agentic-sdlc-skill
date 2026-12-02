---
workstream: F-109 What a module carries (feature documents, needed guides)
level: L3
branch: claude/f109-module-export
status: PLANNED
since: 2026-11-30
next: owner approves or amends the design in ANALYSIS_module_export.md; no code before that
details: ANALYSIS_module_export.md
updated: 2026-12-02
---
# HANDOFF: module export (ephemeral — deleted at closure)

## Resume state

Analysis only so far, by the owner's request (REQUEST_module_export.md R1); committed on
the branch, not pushed. The design passed its independent review (REVIEW_LOG.md, row of
2026-11-30); the owner then added the module note and the blind check (R3), reviewed on
their own (row of 2026-12-02), and settled that a partial export carries only what
pertains to it (R4, R5: guide scope, detached parents, children shown to the person);
the owner's approval and the open questions of the Diary come before any code. Probes: `sh ai_docs/solutions/harness_module_export/probe.sh
<sdlc_check.py> <empty dir>` and `python links.py <docs root> <topic slugs> <analysis stems>`.
