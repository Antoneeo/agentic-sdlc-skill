---
workstream: F-110 capability verdict with the wide view
level: L3
branch: feat/capability-wide-view (worktree .claude/worktrees/f110-capability-wide-view)
status: PROGRESS
since: 2026-12-05
next: Increment 1 - write the replay fixture and criteria in harness_capability_wide_view/ before any run.
details: ANALYSIS_capability_wide_view.md, audit/requests/REQUEST_capability_wide_view.md
updated: 2026-12-05
---
# HANDOFF: capability_wide_view (ephemeral — deleted at closure)

## Resume state
Analysis written (IN_PROGRESS), two increments; request record R1-R8. Branch base includes the unpushed efficiency proposal commit 94763c58.

## Next command
Read `ai_docs/vision/project_vision.md` (Status, admission test), then
`skills/agentic-sdlc-skill/architect.md` whole, then draft the ANALYSIS.

## Watch out
Repo is CRLF: edit through content-delta scripts. Shared files are byte-identical
across the four trees: `shared_files.py --update` in each tree's `scripts/`.
