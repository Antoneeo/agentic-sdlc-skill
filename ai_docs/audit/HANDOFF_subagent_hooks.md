---
workstream: F-111 the edit hook checks subagents too
level: L3
branch: feat/subagent-hooks (worktree .claude/worktrees/f111-subagent-hooks)
status: PROGRESS
since: 2026-12-05
next: Spike - capture a real subagent PreToolUse payload and transcript on Claude Code and Codex to see what the hook can read.
details: audit/requests/REQUEST_subagent_hooks.md
updated: 2026-12-05
---
# HANDOFF: subagent_hooks (ephemeral — deleted at closure)

## Resume state
Unit opened: request record R1-R2 and this handoff. No analysis yet. Router:
`GUIDE_hooks.md` (read whole in F-110's session; read it again whole when resuming).
Binding: its P4 (`transcript_facts` keeps Claude's behaviour; user and tool output
never become assistant declarations) and P6 (shared Python copies identical).

## Next command
Spike in `ai_docs/solutions/SPIKE_subagent_hook_payload.md`: does the subagent's
payload carry its own transcript path, and does that transcript hold the brief (the
guides it names) and the subagent's reads?

## Watch out
Repo is CRLF: edit through content-delta scripts. `sdlc_core.py` is shared across the
four trees: `shared_files.py --update` in each tree's `scripts/`. F-110 increment 2
(the read note, FS11) depends on the same answer: share the spike, do not run it twice.
