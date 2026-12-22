---
id: F-111
feature: The edit hook checks subagents too
status: COMPLETED
level: L3
start_date: 2026-12-05
end_date: 2026-12-05
domain: code
---
# Feature Analysis: the edit hook checks subagents too

## Objective

Owner's words: «il fatto che gli hook non funzionino per i subagenti credo sia un baco
critico!» (`audit/requests/REQUEST_subagent_hooks.md` R1). Today the edit check returns
before any check when a subagent edits: the client marks the edit with `agent_id`, or
the transcript is the subagent's own. With implementation delegated to subagents by
default, most edits of an L3 change are never checked against the guides their brief
names. In the Eclosion M161 U4 case (F-110) the author of the E-ISP was a subagent.

This unit makes the edit check verify a subagent's edit against the guides **its
orchestrator named to it**, read whole **by that subagent**, and lets the constraint
recall reach a subagent working for a session that works on an open L3 unit, on
Claude Code. A Codex subagent stays as today, unchecked: Codex Desktop stores the brief
encrypted, so the guides it names cannot be read (R7; evidence in
`harness_subagent_hooks/CODEX_SOURCE.md`).

Scope of «gli hook»: the two hooks that act on an edit — the edit check and the
constraint recall. Session orientation and the per-turn reminder do not concern a
subagent: it runs no triage and gets its context from the brief (`dispatch.md`).

## Feature Vision

Benefit (`vision/project_vision.md`, APPROVED v11): the Core Problem, **myopia** — «an
agent acts from partial understanding». A subagent that edits from half a guide is that
failure, and the F-100 field case measured it (a mid tier read part of the interface
guides in three tasks of four). Goal *Keep understanding durable across sessions*: the
guides reach the work the subagent does. Success Signal 4, *Guides actually reach the
work*: baseline today, no mechanical check on any subagent edit; after, every Claude
Code subagent edit in a project with guides is
checked against the guides its orchestrator named. Precedent: rulings r34 (the edit check, ADMIT, cost owner-accepted)
and r39 (the constraint recall); this unit removes the subagent residual both rows
declared. Non-Goal "No ceremony ratchet": the cost is stated below for the owner.
Non-Goal 1 is not reached: the check names no unit, order or assignee.

## Use Cases / User Needs

Actor: the **solo developer using an AI agent** (Vision Actors), whose orchestrating
session dispatches subagents; the **subagent** is the one the refusal speaks to.

- **UC1** — A subagent told to read `GUIDE_x.md` reads it whole, then edits: the edit
  proceeds, nothing shown.
- **UC2** — A subagent told to read `GUIDE_x.md` edits after reading part of it, or
  none: the edit is refused with one line naming the guide and how to unblock; after
  reading the rest it retries and the edit proceeds.
- **UC3** — A subagent whose orchestrator named no guide edits: the edit proceeds (the
  orchestrator's verdict governs, `dispatch.md`).
- **UC4** — The check cannot find or read the subagent's transcript (another client, an
  older layout, a file too large): the edit proceeds, as today for an unreadable
  transcript.
- **UC5** — A subagent edits a file an open L3 unit binds, for a session that worked on
  that unit and last declared L3: the unit's constraints are recalled into the
  subagent's context, as they are for the session itself.
- **UC6** — A correction sent later to the same subagent names another guide: from then
  on that guide is checked too.

## Functional Spec

- **FS1 — Which edits are a subagent's.** An edit is a subagent's when the client marks
  it with a subagent id, or when the transcript it points to is a file the client keeps
  in a session's subagent folder. Its own transcript is that file, or the file of that
  id in the session's subagent folder. A Codex edit marked with a subagent id
  (`apply_patch`, or a `rollout-*` transcript) is silent, as today (R7). A transcript
  that merely contains subagent records — an older mixed layout, a Codex rollout
  reached without an id — is not treated as a subagent's: it keeps today's silence. An id that is not a plain identifier (letters, digits, `_`,
  `-`, at most 128) is not used to build a path: silent (T1).
- **FS2 — The guides the orchestrator named.** Every message the orchestrator sent to
  the subagent — the brief and any later correction — is read for guide file names; a
  name counts only when that guide exists in the project's guides. A file the subagent
  read, a tool's output and a system note are not the orchestrator's message and are
  not read for names. On Claude Code a message sent while the subagent runs is a meta
  record of origin `coordinator` and counts; peer and notification records do not. A name anywhere in such a message counts: naming a guide to a
  subagent is asking it to read it whole (`dispatch.md` §Guides a subagent must read).
  These messages can only demand reads; they never stand for a verdict or a read (P2).
- **FS3 — The subagent's check.** A subagent's edit is refused while a guide FS2 names
  has not been read whole by that subagent in its own transcript (the same whole-read
  rule as for the session). No level or router verdict is asked of it. The refusal is
  one line of at most 250 characters, naming the unread guides (beyond three: the first
  three and "and N more") and how to unblock: «[sdlc verdict] Your brief names
  GUIDE_x.md, not read whole in this context. Read every line (no offset or limit; past
  the read cap, in chunks to the end), then retry.» Silent when the transcript cannot be
  found or read, when no guide of the project is named, and in a project without guides.
- **FS4 — Constraint recall for a subagent.** For an edit the client marks with a
  subagent id, the recall judges the work of the **orchestrating session** — its
  transcript is the session file beside the subagent folder — by today's rule (an open
  L3 unit binds the file; that session worked on the unit and last declared L3). A
  subagent's transcript reached without an id has no session to judge: silent, as today.
  On Codex the orchestrating session's rollout is not beside the subagent's, so the
  recall stays silent for a Codex subagent, as today (residual, stated in FS5).
  Context only, as today.
- **FS5 — The documents say it.** The enforcement guide's edit-check and recall
  sections drop the subagent residual and state the subagent check and its limits; the
  method summary's session and subagent roles say which edits are checked; the
  repository's hooks guide and Component Map name the subagent path; a ruling extends
  r34/r39 to subagents (as r43 extended them to Codex). Limits stated there: a Codex
  subagent is neither checked nor recalled (FS1, FS4; R7).

Not in scope: a subagent reading a guide its brief missed (F-110 FS5) is not checked —
no mechanical source names that guide; writes made with Bash (residual unchanged).

## Interface Contract

The surface is what a subagent receives when it edits (UC2, UC5). As-is: no refusal and
no recall reach a subagent; the session's own refusals and recall are unchanged.

| Surface | Actor | Flow | Feedback |
|---|---|---|---|
| Edit refusal | subagent | the client calls the PreToolUse edit hook → the hook reads the subagent's transcript and the orchestrator's messages → refuses → the subagent reads the rest → retries → the hook is silent → the edit proceeds | one line, ≤ 250 characters, naming the unread guides and how to unblock |
| Constraint recall | subagent (Claude Code; on Codex none, FS4) | the client calls the PreToolUse recall hook → the hook reads the orchestrating session's transcript and the open units → adds context → the edit proceeds | the same ≤ 15 lines the session gets |

## Capability Ledger

| Capability | Verdict | Component / gap | Evidence |
|---|---|---|---|
| refuse an edit whose duty the transcript does not show | INADEQUATE | `sdlc_core.py::verdict_reason`; gap: returns early for a subagent | guide `GUIDE_hooks.md` read whole; path: `cmd_verdict` → `verdict_reason` → `transcript_facts` / `_read_spans` / `_read_whole`; producers: `verdict_reason` only; instruments: Component Map, router, text search of the four trees and `ai_docs/solutions/harness_*` |
| tell which guides a context read whole | EXISTS | `sdlc_core.py::transcript_facts`, `_read_spans`, `_read_whole` | spike finding 3; design review ran it on a real subagent file (`assistant: 44, sidechain: True`) |
| recall a unit's constraints before an edit | INADEQUATE | `sdlc_core.py::constraints_hook_context`; gap: returns early for a subagent | same guide and search; `cmd_constraints` hook path |
| locate a subagent's own transcript and its session's | MISSING | built as `subagent_transcript` in `sdlc_core.py`, beside the transcript readers | text search for `subagents`, `agent_id`, `agent_transcript_path`: only the early returns and `transcript_events`' Codex normalization |
| read the guides the orchestrator named | MISSING | built as `brief_guides`, separate from `transcript_facts` (P2) | text search for readers of `user` records: none |

The two new functions are phases inside this unit (one consumer each, no own risk
surface beyond T1), not units of their own (`architect.md` §4).

## Guide check

- `GUIDE_hooks.md` (CURRENT) covers this area and was read whole; its P4 and P6 bind.
- No new high-complexity component without a guide; the guide's §Runtime boundary gains
  one sentence.

## Impact

| File | Change |
|---|---|
| `skills/agentic-sdlc-skill/scripts/sdlc_core.py` ×4 (shared) | new `subagent_transcript(payload)` (FS1: subagent and session paths, id check; the client is told apart by the payload — `tool_name == "apply_patch"` or a `rollout-*.jsonl` transcript is Codex, whose subagent is silent; the `_codex` marker set in `verdict_reason`'s `apply_patch` → `Edit` recursion keeps it so) and `brief_guides(path, guides)` (FS2: names from the orchestrator's messages — Claude Code user records and `coordinator` meta records; it shares with `transcript_events` one bounded raw-line reader `_transcript_lines` (`VERDICT_MAX_BYTES` / `VERDICT_LINE_MAX`) and stays a separate function so `transcript_facts` never reads user records (P2); `_GUIDE_NAME_RE`); `verdict_reason` subagent branch (FS3, reusing `transcript_facts` and `_read_whole`; message capped); `constraints_hook_context` subagent branch (FS4) |
| `scripts/test_verdict.py` ×4 (shared) | `test_subagent_is_silent` and `test_subagent_transcript_is_silent_without_agent_id` replaced by the FS1-FS3 cases |
| `scripts/test_constraints.py` ×4 (shared) | `test_silent_for_a_subagent` replaced: recall for a subagent of an L3 session, silent for an L2 session and for a sidechain transcript without an id |
| `ENFORCEMENT.md` ×4 | §3 and the recall section: subagent residual replaced |
| `skills/agentic-sdlc-skill/method.md` | §3 and §4 hook lines |
| `ai_docs/reference/GUIDE_hooks.md` | §Runtime boundary, one sentence |
| `ai_docs/strategic/architecture.md` | Component Map: Validator core and Constraint reader rows name the subagent path |
| `ai_docs/vision/rulings.md` | r81 |
| `ai_docs/solutions/harness_subagent_hooks/` | `probe_subagent_verdict.py` (red on the baseline: both cases silent), `CODEX_SOURCE.md` (R4) |
| `CHANGELOG.md` ×4 | one Unreleased line |

The shared copies count once (`GUIDE_skill_family_changes.md`).

### Preservation constraints

Consumers enumerated by text search over the four trees and the repository's harnesses
(no symbol-graph tool in this project; one instrument, no delta to declare).

| id | bound to | callers | must stay true | evidence |
|---|---|---|---|---|
| P1 | `sdlc_core.py::verdict_reason` | `cmd_verdict`; its own `apply_patch` recursion; `test_verdict.py`; `test_agent_home.py:645` (×4); `solutions/harness_codex_hooks/probe_events.py`; `solutions/harness_whole_guide_read/probe.py` | RELEASED for the session's verdict scope (REQUEST_verdict_per_prompt.md#R6): the session's behaviour unchanged: same refusals, same silences, `apply_patch` handling unchanged for the session (no `agent_id`). Binding: everything but the window in which a verdict counts — the unread-guide refusal, every silence, the `apply_patch` handling and the subagent branch | text search `verdict_reason`; the two probes use neither `agent_id` nor sidechain |
| P2 | `sdlc_core.py::transcript_facts` | `verdict_reason`; `test_verdict.py:454`; `harness_whole_guide_read/probe.py` | RELEASED for `transcript_facts` (REQUEST_verdict_per_prompt.md#R6): Claude records keep their behaviour. Binding: user and tool output never become assistant declarations (GUIDE_hooks P4) | text search `transcript_facts` |
| P3 | `sdlc_core.py::constraints_hook_context`, `transcript_work` | `cmd_constraints` hook path; `test_constraints.py`; `harness_codex_hooks/probe_events.py` | context only, never a permission decision; same budget and silences for the session | text search |
| P4 | `sdlc_core.py` and its shared copies | software, KB, marketing and Course entry points | copies identical; no new runtime file (GUIDE_hooks P6) | `shared_files.py` |

## Security and Threat Model

Surfaces: filesystem (a path built from a payload value), external input (the
orchestrator's messages).

- **T1** — an id with `..` or separators builds a path outside the session folder.
  Mitigation: only a plain identifier of at most 128 characters is used; otherwise silent.
- **T2** — messages naming guides that do not exist, or many: only names present in the
  project's guides count; a wrong name can only demand a read (stricter), never relax.
- **T3** — an oversized transcript or line: the existing bounds; past them, silent.
- **T4** — a user or tool record forging a declaration or a read: the orchestrator's
  messages are read only for guide names; reads and declarations still come from the
  subagent's own assistant records (P2).

## Ceremony cost (Non-Goal "No ceremony ratchet")

| Where | What is added | Size |
|---|---|---|
| Every subagent edit (Claude Code), project with guides | one more bounded transcript read | ~0.2–0.5 s, zero tokens when compliant |
| A subagent that skipped part of a named guide | one refusal and one retry, after reading the rest | ≤ 250 characters; the read is a duty `dispatch.md` already sets |
| A guide named to a subagent in passing (not meant to be read) | that guide read whole before the first edit | its length in tokens; avoided by naming in a brief only the guides to read |
| A subagent editing a bound file of an L3 unit | up to 15 lines of context | as for the session (r39) |
| Every session | nothing: no doctrine line in `SKILL.md` | 0 |

Removed in exchange: the residual "edits through a subagent are not checked" (r34).
The owner is asked to accept the cost at the design presentation.

## Action Plan

- [x] Design review round 1 (Opus, fresh): PASS with 10 WARN, revised.
- [x] R4: Codex facts read from its source (`CODEX_SOURCE.md`); Codex `apply_patch` in scope.
- [x] Scoped re-review (round 2 PASS), then the owner's design approval (R5).
- [x] FS1-FS4 in `sdlc_core.py` with tests (red first), four trees; the probe green.
- [x] FS5 documents; r81.
- [x] Closure review (Opus, fresh): PASS, 4 WARN fixed, 2 CANNOT_VERIFY (one settled on real transcripts, one to the Codex E2E).
- [x] Live check on Claude Code (E2E): refused, then accepted after the read; CV1
  settled. On Codex the real rollouts showed the brief encrypted: the Codex leg is
  silent (R7).
- [x] Closure review, merge brief, merge (R6).

## Test Strategy

- **Probe** (`harness_subagent_hooks/probe_subagent_verdict.py`): a temp project and a
  Claude Code session layout; a subagent edit whose brief names the guide, unread then
  read whole. Baseline: both silent (red, run 2026-12-05). After: refused, then silent.
- **Unit** (`test_verdict.py`, `test_constraints.py`, four trees), each written red
  first: transcript located in both layouts; an id with `..` silent; names from the
  brief and from a later correction; a guide named only in a tool result or a file read
  not counted; refused while unread, partial read refused, whole read passes; no
  project guide named, silent; unreadable transcript silent; a mixed transcript without
  an id keeps today's silence; a user record saying "router: …" never declares; the
  refusal capped at 250 characters with many guides; a correction sent while the
  subagent runs counts, peer and notification records do not; a Codex subagent's
  `apply_patch` is silent, the Codex marker surviving the `apply_patch` recursion; session tests unchanged (P1); recall reaches a subagent of an L3 session, not
  of an L2 one, and not a sidechain transcript without an id.
- **Live** (E2E, Claude Code): a subagent briefed with a real guide edits
  before reading it — refused; reads it — accepted.
- **Battery**: the four suites; `shared_files.py`; `check` CLEAN.

## Diary / Current State

**2026-12-05 — opened and analysed.** Opened in F-110 (R1-R2), spike done
(`SPIKE_subagent_hook_payload.md`): feasible on Claude Code from the subagent's own
transcript. Owner sequenced F-111 before F-110 increment 2 (R3).

**2026-12-05 — design review round 1: PASS with 10 WARN.** Revised: status PLANNED; the
spec states behaviour and the mechanism moved to the Impact; the orchestrator's later
corrections read too (UC6); a name anywhere in its messages counts, cost stated; a mixed
or Codex transcript without an id keeps today's silence; the replaced tests named;
harness callers added; a probe red on the baseline; the refusal capped; scope of «gli
hook» and the Component Map stated. The owner asked why Codex stays unchecked; the
agent prepared a capture of what a Codex hook receives, which the owner will run (R4).
Next: R4 capture, scoped re-review, design presentation.

**2026-12-05 — R4 from Codex source, not a capture.** The capture hook was refused three
times by Codex's own approval review, each round over the probe's privacy filter; the
control cost more than the question. The owner agreed to read the source instead (R4).
Codex 0.159.2 marks a subagent's edit with `agent_id` and points `transcript_path` at the
subagent's own rollout, whose brief is a user-role message (`CODEX_SOURCE.md`). Codex
`apply_patch` enters FS1-FS3; its recall stays silent (FS4). The capture probe is
removed. Next: scoped re-review, design presentation.

**2026-12-05 — design review round 2 (scoped, Opus fresh): PASS with 4 WARN, 1
CANNOT_VERIFY.** Revised: Codex fork spawns inherit the parent's user messages — stated
as a cost and a limit, tested; the Impact names how the code tells Codex from Claude
Code and resolves the transcript before the `apply_patch` recursion; Codex added to the
success signal, cost and contract rows, its recall residual stated in FS5;
`brief_guides` shares one bounded line reader with `transcript_events`; the Codex leg
ships silent if the E2E cannot separate Codex's own messages (CV2). Next: design
presentation to the owner.

**2026-12-05 — implemented (R5 design approved).** Ten new tests written red on the
baseline (the orchestrator's session test green on it, P1), then green. `sdlc_core.py`:
`_transcript_lines` (the one bounded raw reader, now under `transcript_events`),
`subagent_transcript`, `brief_guides`, `_subagent_refusal`; `verdict_reason` and
`constraints_hook_context` lose their early return on `agent_id` and branch on
`subagent_transcript`; the `apply_patch` recursion carries `_codex`. Copied to the four
trees; `shared_files.py` identical. The probe is green (unread refused, read silent).
Codex's own user-role context markers taken from the owner's real rollouts
(`CODEX_SOURCE.md`). The sibling `ENFORCEMENT.md` files carry no residual sentence: each
got one sentence on the subagent check. FS5 documents and r81 written. Next: the four
suites, the live check, closure review.

**2026-12-05 — real-transcript check (Claude Code).** A Haiku subagent briefed to read
`GUIDE_hooks.md` read 20 lines; the new check, run on its real transcript, refused. Sent a
correction, it read the guide whole; the check was silent. The real transcript showed a
correction is recorded as a meta user record with `origin.kind: "coordinator"`, which
`brief_guides` was skipping (UC6 missed): fixed, with a test red without the fix; peer
and task-notification records stay excluded. The live hook itself still runs the
installed validator: the post-install check is the E2E script.

**2026-12-05 — closure review (Opus, fresh): PASS, 4 WARN, 2 CANNOT_VERIFY.** Fixed:
an empty or falsy `agent_id` is no id again (P1, tested); `_CODEX_OWN_RE` narrowed to the
two observed openers, so a brief opening with a tag is still read (tested); a test
that fails when the `_codex` marker is dropped (checked by removing it); tests for the
inter-agent message and an oversized subagent transcript. CV on the Claude exclusions
settled on real transcripts: all 13 task-notification and 2 peer records are meta.
CV on the Codex v2 inter-agent shape goes to the Codex E2E (S5). The reviewer also
found `harness_codex_hooks/probe_events.py` red on main as well (pre-existing, not
this unit): recorded in the known-defects register. Next: the owner's merge, then the
post-install E2E.

**2026-12-05 — merged (R6), installed from main, E2E on Claude Code: PASS.** S1-S4 and
R1, R3, R4 pass live with real Haiku subagents in a scratch project; CV1 settled (a
subagent's read is in its transcript when the hook fires). R2 by unit test only. Codex
S5-S6 wait on the owner's Codex session; until they run, the Codex leg is verified from
source and synthetic rollouts only.

**2026-12-05 — Codex leg silent (R7).** The owner's Codex Desktop 0.173 run produced
real subagent rollouts: the spawn is a fork carrying the parent's user messages, the
brief travels encrypted (in the parent's `spawn_agent` call and after the child's
`inter_agent_communication_metadata`), and the child's `apply_patch` went through the
`exec` wrapper. The check would demand guides named in the owner's prompt and miss the
brief's. On the owner's word the Codex subagent returns to silent: `subagent_transcript`
returns no transcript for it, `brief_guides` reads Claude records only, the Codex
tests replaced by a silence test and a marker test (fails without the marker). Docs,
r81 and CHANGELOG say Claude Code only.
