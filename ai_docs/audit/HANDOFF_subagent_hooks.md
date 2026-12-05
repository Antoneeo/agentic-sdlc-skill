---
workstream: F-111 the edit hook checks subagents too
level: L3
branch: feat/subagent-hooks (worktree .claude/worktrees/f111-subagent-hooks)
status: PROGRESS
since: 2026-12-05
next: Write ANALYSIS_subagent_hooks.md from SPIKE_subagent_hook_payload.md (Claude Code check from the subagent's own transcript; Codex fail-open).
details: audit/requests/REQUEST_subagent_hooks.md
updated: 2026-12-05
---
# HANDOFF: subagent_hooks (ephemeral — deleted at closure)

## Resume state
Spike done: solutions/SPIKE_subagent_hook_payload.md. No analysis yet. Router:
`GUIDE_hooks.md` (read whole in F-110's session; read it again whole when resuming).
Binding: its P4 (`transcript_facts` keeps Claude's behaviour; user and tool output
never become assistant declarations) and P6 (shared Python copies identical).

## Next command
Draft the ANALYSIS: verdict_reason and constraints_hook_context for subagents, brief guide extraction, transcript resolution.

## Watch out
Repo is CRLF: edit through content-delta scripts. `sdlc_core.py` is shared across the
four trees: `shared_files.py --update` in each tree's `scripts/`. F-110 increment 2
(the read note, FS11) depends on the same answer: share the spike, do not run it twice.
