---
description: F-096 - the router-verdict hook credits a verdict declared anywhere earlier in the session, so a new unit of work is edited without one. A verdict counts only after the owner's latest message (Claude Code). D1–D3 and design approved (R3).
status: IN_PROGRESS
feature: F-096
id: F-096
start_date: 2026-11-13
level: L3
branch: claude/verdict-per-prompt
domain: code
---
# ANALYSIS: A router verdict counts only after the owner's latest message (F-096)

## Objective

The verdict hook (r34, F-076) refuses an edit until the session shows a guide-router
verdict. "The session" is the whole transcript, so after one verdict every later unit of
work in the same session is edited without a new one. Field case (REQUEST R1): a long
UPTK session had declared a verdict days earlier; on 2026-11-13 the agent began a new
unit (a guide for a voice demo), wrote it with no level and no router lookup, and the
hook let every edit through. The owner chose the fix: a verdict counts only when it was
declared after the owner's latest message (R1, «Sì, correggilo»).

## Feature Vision

- **North Star served:** anti-myopia. The verdict is the visible proof that the router
  was consulted for the work at hand; a verdict written for another unit proves nothing
  about this one.
- **Actors** (`project_vision.md` §Actors):
  - *Solo developer* — expects ceremony proportional to risk. Pays one verdict line per
    message of theirs that leads to an edit (cost table below). Gains: a new request in a
    long session can no longer be edited on a stale verdict.
  - *Team lead* coordinating several sessions — the coordinating session receives many
    harness events (side-session reminders, task notifications). They do not count as
    owner messages (FS1), so coordination traffic adds no ceremony.
  - *Practitioner* in a non-code domain (kb, marketing, course lenses) — the same hook
    and the same duty sentence reach them (FS7); same cost and gain as the Solo
    developer.
  - Any of these Actors working on Codex (r43) — unchanged until decision D2.
- **Non-Goal touched:** "No ceremony ratchet, at any level" — the per-message line
  reaches L1 (`Level: L1`). CONTESTED; to be ruled by the owner as r45 (decision D1), on
  r34's precedent and with the cost below.
- **Success signal:** replayed on a live Claude Code session with an old verdict, the
  first edit after a new owner message is refused, and passes once the line is written
  (Action Plan step 6).

## Diagnosis — the mechanism

`transcript_facts` (`sdlc_core.py`) scans every assistant entry of the transcript and sets
`declared`/`trivial`/`named` once, never clearing them. User entries are never read
(`transcript_events` yields assistant entries only). ENFORCEMENT.md §3 lists the effect as
an accepted residual: "a verdict anywhere earlier in the session counts". F-076 chose it
on purpose (`ANALYSIS_guide_verdict_check.md` §Elicitation): "per-turn would refuse
legitimate continuation work at a retry each". This unit reverses that weighing, at the
owner's request (R1), and states its cost (D1).

Field measurement (`harness_verdict_per_prompt/probe.py`, the session transcript of R1,
24 MB): `transcript_facts` returns `declared: True, trivial: True`, so `verdict_reason`
returns None for any edit.

Record shapes of that transcript, counted by `harness_verdict_per_prompt/shapes.py`
(2026-11-13). Each text block is labelled by the tag it opens with (`plain`: none);
`origin` is the record's own `origin.kind` field, written by the client (`absent`: the
record has no such field):

| Count | Record | Text tags | Flags | origin | Owner message? |
|---|---|---|---|---|---|
| 1047 | user | `tool_result` blocks | | absent | no |
| 74 | user string | plain | | human | **yes** |
| 27 | user string | `system-reminder` (side-session events) | | absent | no |
| 23 | user string | plain | meta | peer | no |
| 11 | queued `task-notification` | `task-notification` | | task-notification | no |
| 9 | queued `prompt` | plain (sent mid-turn) | | human (on the attachment) | **yes** |
| 1 | queued `prompt`, a **list** of text blocks | `system-reminder` + plain ("Sì, scrivila") | | human (on the attachment) | **yes** |
| 6 | user list | plain | meta | absent | no |
| 6 | user list | `system-reminder` + plain (owner typed while a reminder was pending) | | human | **yes** |
| 4 | user string | plain | summary | absent | no |
| 3 | user string | `pasted_content` | | human | **yes** |
| 3 | user string | `task-notification` | | task-notification | no |
| 2 | user string | `command-name` (`/compact`, `/auto-mode-setup`, older client) | | absent | **yes** |
| 2 | user string | `local-command-caveat` | meta | absent | no |
| 1 | queued `prompt` | `cross-session-message` | | peer | no |
| 1 | queued `prompt` | `system-reminder` | | absent | no |
| 1 | user list | `[Request interrupted by user for tool use]` | | absent | no |
| 1 | user string | `command-message` (`/agentic-sdlc`) | | human | **yes** |
| 1 | user string | `local-command-stdout` | | absent | no |
| 1 | user string | plain | meta | absent | no |

Owner messages: 96 (94 marked `origin: human`, 2 older slash commands with no `origin`
field); the hook ignores all of them today. Where the field is present, `origin.kind ==
"human"` separates owner from harness exactly in this transcript; leading tags alone
misclassify the 6 reminder-plus-owner-text records and 2 queued non-owner prompts. No
image prompt and no Codex transcript exist on this machine: those shapes are not measured.

## Use Cases / User Needs

- UC1 — *Solo developer* starts a new request in a long session: the agent's first edit
  for it waits for a verdict written after that request (EXISTS: Rule Zero, reminder;
  NEW: the check).
- UC2 — *Solo developer* sends a correction mid-turn: the agent restates the verdict
  before its next edit, since the work may have changed (NEW).
- UC3 — *Solo developer* lets the agent work on one request across many tool calls: one
  verdict after the request covers all of them (EXISTS, unchanged).
- UC4 — *Team lead*: harness events in a coordinating session (side-session reminders,
  task notifications, messages from other sessions) do not force a new verdict (NEW
  rule, preserves today's cost).
- UC5 — *Solo developer* and *Team lead* rely on the hook proving the router was
  consulted for the work being edited, not for earlier work (Vision: myopia is the
  failure this skill prevents).

## Functional Spec

- FS1 — **Owner message** (Claude Code). A transcript record is an owner message when it
  is a user text record (not a tool result, not marked meta, not a compaction summary) or
  a prompt the owner queued mid-turn, and:
  - the record carries the client's `origin` marker: its kind is `human`. Any other kind
    (`peer`, `task-notification`, …) is not an owner message. For a queued prompt the
    marker sits on the queued attachment, not on the transcript record, and the prompt
    is a string or a list of text blocks;
  - the record carries no `origin` marker (older client versions): its first text opens
    with no tag, or with `<pasted_content`, `<command-name>` or `<command-message>`, and
    is not `[Request interrupted …]`.
  Any other shape is not an owner message: an unknown or future format leaves the
  current verdict standing, as today (fail-open).
- FS2 — After each owner message, a verdict, a level-1 declaration and the guides a
  verdict names count only when the agent wrote them after that message.
- FS3 — A guide the agent read whole earlier in the session still counts as read (F-094
  unchanged). Weighed: requiring a re-read per message would make the agent re-read a
  guide it already read whole on every follow-up (heavy, not asked in R1); requiring it
  after a compaction would match the loss of context but is a separate rule R1 does not
  cover. Chosen: unchanged; the compaction case is a residual.
- FS4 — Unchanged: the declaration grammar, every case where the hook cannot tell and
  stays silent (no, oversized or unreadable transcript, unknown format, a subagent), the
  250-character refusal bound. A transcript line past the reader's size bound is skipped
  as today, so it does not count as an owner message.
- FS5 — Codex transcripts: per decision D2. Recommended: unchanged (session scope),
  recorded as a residual and as a divergence from r43 in r45.
- FS6 — Refusal text: "No guide-router verdict since the latest user message; …" in
  place of "in this session", same unblock instruction, ≤250 characters.
- FS7 — Doctrine, four lenses:
  - Rule Zero duty sentence, in every lens that carries one (agentic, kb, mkt, course):
    the level and verdict are declared when operational work starts **and again after
    each user message before the next edit**; restating the same verdict is enough when
    the topic has not moved (the lookup is re-run only when it has, as Phase 4 says).
  - Agentic Rule Zero hook sentence: "until a verdict declared after the user's latest
    message" — on Claude Code; for Codex per D2.
  - `ENFORCEMENT.md` verdict section. Agentic: the scope; the residual "a verdict
    anywhere earlier in the session counts" removed; the Codex residual (per D2), the
    compaction residual (FS3) and the tool-result residual (FS8) added; the cost
    paragraph ("L1 pays nothing beyond writing `Level: L1`") restated per message; r45
    beside r34. Kb, mkt, course (which carry only the scope sentence and the pointer
    "Cost and residuals: r34"): the scope sentence, and r45 beside r34.
- FS8 — Owner text carried inside a tool result (an answer to the agent's question
  dialog, a rejection of a tool call with typed feedback) is not an owner message.
  Weighed: a dialog answer usually settles a question inside the current request, so a
  new verdict adds ceremony without new information — but not always: an answer can
  open a new unit (R1 itself began as an answer to the agent's question, typed rather
  than given in a dialog); a rejection with feedback can redirect the work. Neither
  shape was measured (none in the field transcript). Chosen: excluded; recorded as a
  residual, naming the dialog answer that starts a new unit.

## Interface Contract

Surface: the PreToolUse refusal line, unchanged in idiom (one line, ≤250 characters,
same position). Flows at the responsibility level:

- UC1/UC2 — owner sends a message → the client stores it in the transcript (FS1 shapes)
  → the agent calls Edit/Write → the client runs `sdlc_check.py verdict --hook` →
  `verdict_reason` reads the transcript → no verdict after the latest owner message:
  prints the deny JSON (`permissionDecision: deny`, reason FS6) and the client refuses
  the edit; the agent writes the verdict line and retries → `verdict_reason` returns
  None: the hook prints nothing and the user's normal permission flow applies.
- UC3 — same flow; a verdict already written after the latest owner message: silence.
- UC4 — a harness event is stored (not an FS1 shape) → no reset → silence.

The hook never approves; a refusal is the only output. The per-turn reminder (r19/r44)
already asks for the declaration on every prompt and is unchanged.

## Capability Ledger

| Capability | Verdict | Evidence |
|---|---|---|
| Know the verdicts the agent wrote | EXISTS | `transcript_facts` (`sdlc_core.py`), declared/trivial/named |
| Know where the owner's messages fall in the transcript | MISSING → built | searched `sdlc_core.py`, `knowledge.py`, every entry point for `type == "user"`, `queued_command`, `isMeta`: no reader of user records exists; `scripts/` is ANALYZED in `audit_plan.md`. Built: `transcript_events` yields a `{"type": "prompt"}` marker for FS1 records |
| Scope the verdict to the latest owner message | INADEQUATE → extended | `transcript_facts` resets on the marker (FS2) |

## Guide check

- CURRENT guides covering this work: `GUIDE_hooks.md` and `GUIDE_skill_family_changes.md`,
  both read whole. The second applies as written: the four identical copies count once.
- `GUIDE_hooks.md` becomes partly wrong after this unit, so it is in the Impact:
  - its `## Preservation constraints` copy of F-091 P4 ("Unreleased … Claude conserva il
    proprio comportamento") — updated to the released state after D3;
  - its Runtime-boundary line "`transcript_events` preserves Claude records and
    normalizes recognized Codex …" — gains "and marks owner messages (F-096)";
  - its sentence "F-085 P1–P10 … remain binding" — P2 excepted once released (D3);
  - its snapshot excerpt `#transcript-events`, which `stale` cannot flag (the hash is of
    the snapshot) — re-captured.
- No new high-complexity component without a guide: the change stays inside the
  transcript reader `GUIDE_hooks.md` maps.

## Impact

| Path (four lenses unless noted) | Change | Trace |
|---|---|---|
| `scripts/sdlc_core.py` (shared) | MODIFY `transcript_events`: yields a `{"type": "prompt"}` marker for FS1 records (decided by `origin.kind`, else by leading tag), emitted before the `payload` check, `cwd` untouched. `transcript_facts`: on the marker, `declared`, `trivial` and `named` reset; `read` does not (FS3). `VERDICT_LINE_MAX` unchanged (FS4). `verdict_reason`: refusal text (FS6) | FS1–FS6, FS8, UC1–UC4 |
| `scripts/test_verdict.py` (shared) | ADD the probe's cases C1–C27 as unit tests | FS1–FS6, FS8 |
| `SKILL.md` — agentic Rule Zero (duty and hook sentences); kb `SKILL.md` duty sentence (line 53); mkt `SKILL.md` duty sentence (line 60); course `SKILL.md` duty sentence (line 23) | MODIFY | FS7 |
| `ENFORCEMENT.md` (per lens, verdict section) | MODIFY scope, residuals, cost paragraph, cite r45 | FS7 |
| `scripts/shared_manifest.json` (×4) | regenerated | drift guard |
| `ai_docs/vision/rulings.md` (repo) | ADD r45 (r34 scope growth; distinction lines vs r34 and r19/r44; cost; per D2, the divergence vs r43) | D1, r4 |
| `scripts/postinstall.js` (repo) | MODIFY the comment at lines 66–67 ("refuses an edit when the session declared no guide-router verdict") | FS7 |
| `ai_docs/solutions/ANALYSIS_working_model.md` (repo) | P2 must-stay-true cell prefixed `RELEASED (REQUEST_verdict_per_prompt.md#R<n>)` | D3 |
| `ai_docs/solutions/ANALYSIS_codex_hooks.md` (repo) | P4 must-stay-true cell: the `transcript_facts` Claude-behaviour clause prefixed `RELEASED (…#R<n>)`; the `transcript_work` and "user/tool output never declare" clauses stay binding (carried by F-096 P1/P4) | D3 |
| `ai_docs/reference/GUIDE_hooks.md` (repo) | MODIFY: the P4 row; the Runtime-boundary line; the "F-085 P1–P10 … remain binding" sentence (P2 released per D3); re-capture its snapshot `reference/.sources/hooks-*.md` so the `#transcript-events` excerpt matches the changed code, and update `source_hash` | Guide check |
| `ai_docs/strategic/architecture.md` (repo) | MODIFY the Component Map: the "Constraint reader" row's `transcript_events` description gains the owner-message marker; the "Validator core" row, which describes the verdict check and cites `ANALYSIS_working_model.md` P2, states the per-message scope and the P2 release (D3) | architect pass |
| `ai_docs/solutions/harness_verdict_per_prompt/` (repo) | ADD `probe.py`, `shapes.py` | Execute-Before-Specify |

### Preservation constraints

| id | bound to | callers | must stay true | evidence |
|---|---|---|---|---|
| P1 | `sdlc_core.py::transcript_facts` | `verdict_reason`; `test_constraints.test_transcript_facts_is_unchanged`; `test_verdict` | Same keys (`assistant, sidechain, declared, trivial, named, read`); declaration grammar unchanged; user/tool text never declares (F-091 P4's second clause); `assistant`, `sidechain` and `read` stay session-wide — resetting `assistant` would turn a refusal into fail-open through `verdict_reason`'s `not facts["assistant"]` branch | test_constraints, test_verdict green |
| P2 | `sdlc_core.py::transcript_events` | `transcript_facts`; `transcript_work` | Every assistant/Codex event it yields today is yielded unchanged and in order; the marker has `type: prompt`, which both consumers skip before counting (`type != "assistant"`). Per D2 (recommended): the marker is emitted only for Claude `user`/`attachment` records; that Codex never writes those record types is CANNOT VERIFY here (no Codex transcript) | test_constraints and test_verdict Codex tests green; `transcript_work` level/touched unchanged |
| P3 | `sdlc_core.py::verdict_reason` | `cmd_verdict`; apply_patch recursion; test_verdict | Fail-open on anything it cannot tell; never allows; reason ≤250 chars, echoes no transcript text | test_verdict size/echo tests green |
| P4 | `sdlc_core.py::transcript_work` | `constraints_hook_context` | Unchanged: the constraints hook keeps session scope (it informs, never refuses) | test_constraints green unmodified |

Consumers enumerated by grep (no symbol-graph tool in this Standalone repo):
`transcript_facts` 1 production caller (`verdict_reason`) + tests; `transcript_events`
2 production callers (`transcript_facts`, `transcript_work`); four identical copies.

### Owner decisions (all approved as recommended, REQUEST R3)

| id | Question | Recommendation |
|---|---|---|
| D1 | Rule r45: accept one verdict line per owner message that leads to an edit, including continuations ("ok", "continua"), the cost F-076 rejected | Accept: it is what R1 asked, and the per-turn reminder already asks for it |
| D2 | Codex: per-message scope too, or session scope for now | Session scope for now, residual and r45 divergence vs r43; extend when a real Codex transcript can be probed. Choosing per-message for Codex needs another design pass: FS1 defines Claude records only and C11 expects Codex unchanged |
| D3 | Release F-085 P2 and the `transcript_facts` Claude clause of F-091 P4 | Release: without it the change cannot be made |

### Behaviour that now refuses what passed before (accepted only by D1)

- An agent that declared a verdict for an earlier message and edits after a new one is
  refused once, and retries after writing the line. This includes continuation messages
  ("ok", "continua", "Sì, committa").
- A mid-turn message, a pasted text, a message typed while a side-session reminder was
  pending, and a slash command the owner typed are owner messages: each needs a new line
  before the next edit.
- Harness events (side-session reminders, task notifications, messages from other
  sessions, local command output, a rejected tool call) are not: no new line.

### Ceremony cost (for r45)

| Cost | Size | Who pays |
|---|---|---|
| Verdict line per owner message that leads to an edit | ~15 tokens; L1: `Level: L1`. Field session: 96 owner messages, 0 checked today | every level, only in projects with guides, only on Claude Code (per D2) |
| Refusal + retry when the line is missing | ≤250 chars, one retry | only non-compliant turns |
| Hook latency | measured at step 6 on the 28 MB field transcript: ~450 ms per edit, against 375–475 ms before (within run-to-run noise) | every edit, as today |
| Doctrine bytes | measured at closure: agentic SKILL.md +212, ENFORCEMENT.md +1033; kb and mkt SKILL.md +124, course +112; their ENFORCEMENT.md +37 each | every session reading them |

### Residuals

- Codex: per D2 (recommended: session scope unchanged).
- After a compaction, guides read before it still count as read (FS3).
- A user line over 1 MB is skipped unparsed and does not reset (FS4).
- An owner message in a shape outside FS1 (a future client format, an `origin` kind the
  client may rename, a prompt opening with another `<tag` in a record with no `origin`)
  does not reset: fail-open. The `origin` field is the client's own, undocumented
  marker; its stability across client versions is not known.
- Owner text inside a tool result (dialog answer, rejection with feedback) does not
  reset (FS8).
- Writes from the shell and subagent edits stay unchecked, as today.
- An owner prompt holding only an image, no text block, does not reset (FS1: text).
- The no-verdict refusal is 249 characters with `ai_docs`: a `--docs-dir` name longer
  than 8 characters takes it past the 250 bound.

## Security and Threat Model

- T1 — The hook now reads user entries' types, flags and the first characters of their
  text, to classify them; it never echoes their text (the reason line names no
  transcript content). Bounded by the existing size limits.
- T2 — An owner message cannot declare a verdict: user text is only a reset signal,
  never a declaration (P1).
- T3 — A transcript shape the reader does not recognise as an owner message leaves the
  old verdict standing: fail-open, the pre-F-096 behaviour, never a false refusal from an
  unknown record (FS1 is an allowlist).
- T4 — Over-refusal: a record misread as an owner message costs one verdict line, never
  a blocked session (the unblock is always a line the agent can write).

## Action Plan

1. Probe RED on the pre-change code (done: 11 of 27 cases differ; field transcript
   `declared: True`).
2. Independent design review until PASS; owner decisions D1–D3; owner design approval.
3. Tests from the probe cases RED; implement; GREEN.
4. Doctrine in four lenses, r45, released P rows, GUIDE_hooks, Component Map,
   postinstall comment; copies and manifests; doctrine replay RED → GREEN.
5. Full batteries in four lenses, `node scripts/test_clients.js`, `shared_files.py`,
   `sdlc_check.py check`.
6. Install locally and replay on a live session: a new owner message without a verdict
   is refused, with one it passes. This also proves that a verdict written in the same
   turn reaches the transcript before PreToolUse fires.
7. Closure review, E2E script, merge brief, commit on the branch; release is the owner's
   (GUIDE_release.md).

## Test Strategy

- `test_verdict.py`: C1–C26 as unit tests — every FS1 shape, without `origin` (typed,
  list, mid-turn, pasted, slash command; side-session reminder, task notification string
  and queued, local command output, rejected tool call, meta, compaction summary, tool
  results) and with it (typed and queued `human`, reminder-plus-owner-text `human`,
  queued reminder with none, queued and plain `peer`, queued list prompt `human` on the
  attachment — C27); FS3 (C19), FS4 (C20), FS6 text and length (C1), Codex unchanged
  per D2 (C11). Shown RED against the pre-change copy (11 of 27 differ) and GREEN after.
- Doctrine replay (FS7, Execute-Before-Specify for text): the R1 case — a new owner
  message, then edits with no verdict after it — read against the old and the new
  sentences, recorded in `harness_verdict_per_prompt/doctrine_replay.md`. Expected RED
  under the old text (the hook sentence "until the session shows a verdict" and the
  ENFORCEMENT residual make the edit compliant; the duty sentence "when you start
  operational work" leaves a continuation message undecided) and GREEN under the new
  (both name the latest user message).
- `harness_verdict_per_prompt/probe.py` (same cases) and `shapes.py` (the measurement).
- Full `unittest discover` in the four lenses; `test_constraints` unmodified.
- Live replay after a local install (step 6).

## Diary / Current State

**2026-11-13 — design drafted.** Field case, mechanism, probe RED (5/11).

**2026-11-13 — design review, 3 rounds: FAIL → FAIL → PASS** (findings in
REVIEW_LOG). R1: harness events counted as prompts, Impact and Guide check incomplete;
FS1 rewritten as an allowlist from `shapes.py`. R2: leading tags misread 6 owner texts
and 2 queued non-owner prompts; FS1 now decides by `origin.kind`. R3: queued list
prompt (C27) and doctrine replay added before code. Budget ≤350 lines.

**2026-11-13 — approved (REQUEST R3), implemented.** D1–D3 as recommended. Tests RED
10 of 22 new, then GREEN; four lenses identical; doctrine, r45, P releases, Component
Map, GUIDE_hooks done; doctrine replay RED → GREEN (`doctrine_replay.md`). Batteries:
agentic 646, kb 959, mkt 634, course 652 OK; `test_clients.js` 76/76; probe 27/27.
Live (step 6): the package installed globally; on the field transcript cut after the
owner's "Sì, approvo" the installed hook denies, and once the verdict line is included
it is silent; the verdict text entry precedes the Edit entry by ~5 s, so a same-turn verdict
reaches the hook in time.

**2026-11-13 — closure review: PASS (0 BLOCK, 6 WARN, 3 NOTE).** Fixed: memory index
regenerated; the GUIDE_hooks snapshot re-captured in full against the code (four stale
excerpts, three added) and renamed to its hash `hooks-933a30f5.md`; the module usage
text; this file's Impact (C27), cost table and Diary; NOTEs recorded as residuals.
Scoped re-review of the fixes: PASS (two Diary wording NOTEs, fixed). Committed on
`claude/verdict-per-prompt`; merge and release are the owner's.
