---
description: Spike for F-111 - what the edit hook can read when a subagent edits, on Claude Code and Codex; outcome - feasible on Claude Code from the subagent's own transcript, Codex stays fail-open.
status: CURRENT
---
# Spike: what the edit hook can read for a subagent (F-111)

**Question.** When a subagent edits a file, can the PreToolUse hook verify that it read
whole every guide named in its brief? Read-only, run 2026-12-05 by a Sonnet subagent on
the code, the repository tests, the official hooks documentation and three real subagent
transcripts of this repository's sessions; no hook or setting changed.

## Findings

1. **Claude Code payload.** The documented common fields (`session_id`,
   `transcript_path`, `cwd`, ...) plus, inside a subagent, `agent_id` and `agent_type`
   (code.claude.com/docs/en/hooks). Whether `transcript_path` is the parent's or the
   subagent's own is not documented for PreToolUse; for SubagentStop the docs say it is
   the main session's, with `agent_transcript_path` for the subagent's. The repository
   already treats it as unknown (`test_verdict.py` lines 311-313).
2. **The subagent's transcript** is `<projects>/<project>/<session_id>/subagents/agent-<agent_id>.jsonl`.
   Its first record is a `user` record with `isSidechain: true` whose `message.content`
   is the brief as a string: the guide names the orchestrator gave are readable there.
   Assistant records carry `isSidechain: true`, `agentId`, `cwd`, and `tool_use` blocks
   (with an extra `caller` key) for each Read, with `file_path` (offset and limit when
   given). Tool results are plain `cat -n` text, with no line-count field.
   `.meta.json` holds the agent type and model, not the brief.
3. **The parser already reads it.** `transcript_events` and `transcript_facts`
   (`sdlc_core.py`) take these records unchanged; `_read_spans` credits Read calls by
   guide file name, as for the main session. What is missing: an early return on
   `agent_id` and on `sidechain` in `verdict_reason` (and in the constraints hook), the
   extraction of guide names from the brief, and locating the subagent's file.
4. **Codex: CANNOT_VERIFY.** `transcript_events` normalizes `isSidechain` from an
   `agent_id` in Codex rollout records, but nothing in the repository shows that a Codex
   subagent's `apply_patch` payload carries a subagent marker or its own transcript.
5. **P4 of `GUIDE_hooks.md` holds** if the brief is read by a separate extraction and
   never through the declaration path: `transcript_facts` reads assistant records only,
   so a brief, a tool result or a user message still cannot declare a router verdict.
   The brief is written by the orchestrator: names in it can only demand reads, so a
   wrong name makes the check stricter, never looser.

## Outcome

**Feasible on Claude Code, with no capture needed.** The design resolves the subagent's
file in both possible cases: if `transcript_path` already lies under `subagents/`, it is
the subagent's own; otherwise the file is `<transcript_path without .jsonl>/subagents/agent-<agent_id>.jsonl`.
A path that resolves to nothing keeps the check silent (fail-open, as today for an
unreadable transcript). What the check can verify: each guide named in the brief has
Read calls whose spans cover it whole (`_read_whole`, unchanged). What it cannot: that a
read succeeded — a failed Read counts, as it does in the main session today.

**Codex stays fail-open** until a captured subagent payload shows a marker and a
transcript; recorded as a residual, not built blind. The live check of the Claude Code
path is a real subagent edit refused and then accepted, in the unit's E2E test, after
implementation.

Reclassification: the production change is F-111 at L3 (enforcement, shared validator
across the four trees, `GUIDE_hooks.md` P4 and P6 binding).
