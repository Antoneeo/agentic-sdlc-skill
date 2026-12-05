---
id: F-111
feature: The edit hook checks subagents too
status: IN_PROGRESS
level: L3
start_date: 2026-12-05
end_date:
domain: code
---
# Feature Analysis: the edit hook checks subagents too

## Objective

Owner's words: «il fatto che gli hook non funzionino per i subagenti credo sia un baco
critico!» (`audit/requests/REQUEST_subagent_hooks.md` R1). Today the verdict hook
(`sdlc_core.py::verdict_reason`) returns before any check when a subagent edits: the
client marks the edit with `agent_id`, or the transcript is the subagent's own. With
implementation delegated to subagents by default, most edits of an L3 change are never
checked against the guides their brief names. In the Eclosion M161 U4 case (F-110) the
author of the E-ISP was a subagent.

This unit makes the hook check a subagent's edit against the guides **its brief**
names, read whole **by that subagent**, and lets the constraint recall reach a subagent
working for a session that works on an open L3 unit. Claude Code only; Codex stays
fail-open (spike).

## Feature Vision

Benefit (`vision/project_vision.md`, APPROVED v11): the Core Problem, **myopia** — «an
agent acts from partial understanding». A subagent that edits from half a guide is that
failure, and the F-100 field case measured it (a mid tier read part of the interface
guides in three tasks of four). Goal *Keep understanding durable across sessions*: the
guides reach the work that the subagent does. Success Signal 4, *Guides actually reach
the work*: baseline today, no mechanical check on any subagent edit; after, every
Claude Code subagent edit in a project with guides is checked against its brief.
Precedent: rulings r34 (the verdict hook, ADMIT, cost owner-accepted) and r39 (the
constraint recall); this unit removes the subagent residual both rows declared. Non-Goal
"No ceremony ratchet": the cost is stated below for the owner. Non-Goal 1 is not reached:
the hook names no unit, order or assignee.

## Use Cases / User Needs

Actor: the **solo developer using an AI agent** (Vision Actors), whose orchestrator
session dispatches subagents; the **subagent** is the one the refusal speaks to.

- **UC1** — A subagent whose brief names `GUIDE_x.md` reads it whole, then edits: the
  edit proceeds, nothing shown.
- **UC2** — A subagent whose brief names `GUIDE_x.md` edits after reading part of it, or
  none: the edit is refused with one line naming the guide and how to unblock; after
  reading the rest it retries and the edit proceeds.
- **UC3** — A subagent whose brief names no guide edits: the edit proceeds (no duty to
  check; the orchestrator's verdict governs, `dispatch.md`).
- **UC4** — The hook cannot find or read the subagent's transcript (another client, an
  older layout, a file too large): the edit proceeds, as today for an unreadable
  transcript.
- **UC5** — A subagent edits a file an open L3 unit binds, for a session that worked on
  that unit and last declared L3: the unit's constraints are recalled into the
  subagent's context, as they are for the session itself.

## Functional Spec

- **FS1 — Locating the subagent's transcript** (`sdlc_core.py`, new
  `subagent_transcript(payload)`). When the payload carries `agent_id`: if
  `transcript_path` already lies in a `subagents` folder and is named
  `agent-<agent_id>.jsonl`, that file; otherwise `<transcript_path without .jsonl>/
  subagents/agent-<agent_id>.jsonl`. `agent_id` is accepted only when it matches
  `[A-Za-z0-9_-]{1,128}` (T1). A path that does not resolve to a file returns None. When
  the payload has no `agent_id` but the transcript is a sidechain (`transcript_facts`
  says so), the transcript itself is the subagent's.
- **FS2 — The brief's guides** (`sdlc_core.py`, new `brief_guides(path)`). The first
  `user` record of the subagent's transcript is its brief (`isSidechain: true`,
  `message.content` a string or text blocks). Guide names are taken from it with the
  existing `_GUIDE_NAME_RE`. A separate read, never through `transcript_facts`: a brief
  can only demand reads, never declare a verdict (P4; spike finding 5). Bounded like the
  transcript (`VERDICT_MAX_BYTES`, `VERDICT_LINE_MAX`); the first user record only.
- **FS3 — The subagent check** (`verdict_reason`). For a Claude Code edit with
  `agent_id`, or a sidechain transcript: resolve the subagent's transcript (FS1); read
  its facts with the unchanged `transcript_facts`; take the brief's guides (FS2) that
  exist in the project's `reference/`; refuse when one is not read whole by the
  subagent (`_read_whole`, unchanged): «[sdlc verdict] Your brief names GUIDE_x.md, not
  read whole in this context. Read every line (no offset or limit; past the read cap, in
  chunks to the end), then retry.» No level or router verdict is asked of a subagent
  (`dispatch.md`: it declares none). Silent when the transcript cannot be found or read,
  when the brief names no guide of the project, and in a project without guides.
  `apply_patch` with `agent_id` (Codex) stays silent.
- **FS4 — Constraint recall for a subagent** (`constraints_hook_context`). For a Claude
  Code edit with `agent_id`, the work facts come from the **orchestrator's** transcript:
  `transcript_path` when it is not in a `subagents` folder, otherwise
  `<session folder>.jsonl` beside it. The existing rule then applies unchanged (an open
  L3 unit binds the file; that session worked on the unit and last declared L3). The
  recall stays context only.
- **FS5 — Documents.** `ENFORCEMENT.md` §3 (verdict) and the recall section: the
  subagent residual replaced by the subagent check and its limits; `method.md` §3 and §4
  ("silent … for subagents' edits", "Not checked by a hook: its edits"); the repository's
  `GUIDE_hooks.md` §Runtime boundary, one sentence; ruling r81 in `vision/rulings.md`
  (the extension of r34/r39 to subagents, as r43 extended them to Codex).

Not in scope: a subagent reading a guide its brief missed (F-110 FS5) is not checked —
no mechanical source names that guide; Codex subagents (no marker or transcript seen,
spike finding 4); writes made with Bash (residual unchanged).

## Interface Contract

The surface is the refusal a subagent receives (UC2). As-is: no refusal reaches a
subagent; the main session's two refusals stay unchanged.

| Surface | Actor | Flow | Feedback |
|---|---|---|---|
| PreToolUse refusal on a subagent's edit | subagent | edit → refused → read the rest → retry → proceeds | one line, ≤ 250 characters, naming each unread brief guide and how to unblock |
| PreToolUse recall on a subagent's edit | subagent | edit of a bound file → constraints in context → edit proceeds | the same ≤ 15 lines the session gets |

## Capability Ledger

| Capability | Verdict | Component / gap | Evidence |
|---|---|---|---|
| refuse an edit whose duty the transcript does not show | INADEQUATE | `sdlc_core.py::verdict_reason`; gap: returns early for a subagent | guide `GUIDE_hooks.md` read whole; path: `cmd_verdict` → `verdict_reason` → `transcript_facts`/`_read_spans`/`_read_whole`; producers: `verdict_reason` only; instruments: Component Map, router, text search of `sdlc_core.py` and the four trees |
| tell which guides a session read whole | EXISTS | `sdlc_core.py::transcript_facts`, `_read_spans`, `_read_whole` | spike finding 3: subagent records parse unchanged; same evidence as above |
| recall a unit's constraints before an edit | INADEQUATE | `sdlc_core.py::constraints_hook_context`; gap: returns early for a subagent | same guide and search; `cmd_constraints` hook path |
| locate a subagent's transcript | MISSING | no component; built as `subagent_transcript` in `sdlc_core.py` beside the transcript readers | text search for `subagents`, `agent_id`, `agent_transcript_path` in the four trees: only the early returns and `transcript_events`' Codex normalization |
| read the guides a brief names | MISSING | built as `brief_guides`, separate from `transcript_facts` (P4) | text search for `isSidechain`, `"user"` record readers: none reads user records |

The two new functions are phases inside this unit (one consumer each, no own risk
surface beyond T1), not units of their own (`architect.md` §4).

## Guide check

- `GUIDE_hooks.md` (CURRENT) covers this area and was read whole; P4 and P6 bind.
- No new high-complexity component without a guide: the two functions are small; the
  guide's §Runtime boundary gains one sentence.

## Impact

| File | Change |
|---|---|
| `skills/agentic-sdlc-skill/scripts/sdlc_core.py` ×4 (shared) | `subagent_transcript`, `brief_guides` (new); `verdict_reason`, `constraints_hook_context` (subagent branches) |
| `scripts/test_verdict.py` ×4 (shared) | subagent cases replace `test_subagent_is_silent` and `test_subagent_transcript_is_silent_without_agent_id` |
| `scripts/test_constraints.py` ×4 (shared) | recall for a subagent of an L3 session |
| `ENFORCEMENT.md` ×4 | §3 and the recall section: subagent residual replaced |
| `skills/agentic-sdlc-skill/method.md` | §3 and §4 hook lines |
| `ai_docs/reference/GUIDE_hooks.md` | §Runtime boundary, one sentence |
| `ai_docs/vision/rulings.md` | r81 |
| `CHANGELOG.md` ×4 | one Unreleased line |

The shared copies count once (`GUIDE_skill_family_changes.md`).

### Preservation constraints

Consumers enumerated by text search over the four trees (no symbol-graph tool in this
project; delta: none to declare, one instrument).

| id | bound to | callers | must stay true | evidence |
|---|---|---|---|---|
| P1 | `sdlc_core.py::verdict_reason` | `cmd_verdict`; its own `apply_patch` recursion; `test_verdict.py`; `test_agent_home.py:645` (×4 trees) | the main session's behaviour unchanged: same refusals, same silences, `apply_patch` handling unchanged | text search `verdict_reason` in the four trees |
| P2 | `sdlc_core.py::transcript_facts` | `verdict_reason`; `test_verdict.py:454` | Claude records keep their behaviour; user and tool output never become assistant declarations (GUIDE_hooks P4) | text search `transcript_facts` |
| P3 | `sdlc_core.py::constraints_hook_context` | `cmd_constraints` hook path; `test_constraints.py` | context only, never a permission decision; same budget and silences for the main session | text search `constraints_hook_context` |
| P4 | `sdlc_core.py` and its shared copies | software, KB, marketing and Course entry points | copies identical; no new runtime file (GUIDE_hooks P6) | `shared_files.py` |

## Security and Threat Model

Surfaces: filesystem (a path built from a payload value), external input (the brief).

- **T1** — `agent_id` with `..` or separators builds a path outside the session folder.
  Mitigation: `agent_id` matched against `[A-Za-z0-9_-]{1,128}`; otherwise silent.
- **T2** — a brief naming guides that do not exist, or many: only names present in the
  project's `reference/` count; a wrong name can only demand a read (stricter), never
  relax the check.
- **T3** — an oversized brief or transcript: the existing bounds; past them, silent.
- **T4** — a user or tool record forging a declaration: the brief is read separately and
  only for guide names; `transcript_facts` still reads assistant records only (P2).

## Ceremony cost (Non-Goal "No ceremony ratchet")

| Where | What is added | Size |
|---|---|---|
| Every subagent edit, Claude Code, project with guides | one more transcript file read (bounded) | ~0.2–0.5 s, zero tokens when compliant |
| A subagent that skipped part of a brief guide | one refusal and one retry, after reading the rest | ≤ 250 characters; the read is a duty `dispatch.md` already sets |
| A subagent editing a bound file of an L3 unit | up to 15 lines of context | as for the session (r39) |
| Every session | nothing: no doctrine line in `SKILL.md` | 0 |

Removed in exchange: the residual "edits through a subagent are not checked" (r34).
The owner is asked to accept the cost at the design presentation.

## Action Plan

- [ ] Design review (Opus, fresh), then the owner's design approval.
- [ ] FS1-FS4 in `sdlc_core.py` with tests (red first), four trees.
- [ ] FS5 documents; r81.
- [ ] Live check: one real subagent edit refused, then accepted after the read (E2E).
- [ ] Closure review, merge brief, merge.

## Test Strategy

- **Unit** (`test_verdict.py`, `test_constraints.py`, four trees), each written red
  first: transcript located in both layouts; `agent_id` with `..` silent; brief guides
  extracted from string and block content; a subagent with a brief guide unread is
  refused, read whole passes, partial read refused; brief naming no project guide
  silent; unreadable subagent transcript silent; a user record saying "router: …" never
  declares; `apply_patch` with `agent_id` silent; main-session tests unchanged (P1);
  recall reaches a subagent of an L3 session, not of an L2 one.
- **Live** (E2E, Claude Code): a subagent briefed with a real guide edits before reading
  it — refused; reads it — accepted.
- **Battery**: the four suites; `shared_files.py`; `check` CLEAN.

## Diary / Current State

**2026-12-05 — opened and analysed.** Opened in F-110 (R1-R2), spike done
(`SPIKE_subagent_hook_payload.md`): feasible on Claude Code from the subagent's own
transcript; Codex stays fail-open. Owner sequenced F-111 before F-110 increment 2 (R3).
Next: design review.
