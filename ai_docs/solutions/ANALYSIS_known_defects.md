---
id: F-107
feature: Known-defects register - one line per defect found and not fixed, read for the place a change reaches, deleted by the fixing change
description: F-107 - a defect seen and not fixed had no home outside one unit's analysis; the register (Vision v10, Non-Goal 1) keeps it in one file, read at L2/L3 for the files a change reaches, with one advisory check for lines whose path is gone.
status: PLANNED
level: L3
start_date: 2026-11-21
domain: code
---
# Feature Analysis: Known-defects register (F-107)

## Objective

Owner request (`REQUEST_finding_scope.md` R3: «un registro dei difetti noti in modo da
poter depositare un difetto senza affrontarlo subito»), split from F-106 (R4) and admitted
by Vision v10 (Non-Goal 1, approved 2026-11-21, `REQUEST_known_defects.md` R5). Today a
defect found outside a change lives in that unit's ANALYSIS (F-106) or in a reply; a
defect seen at L1/L2 or reported by the owner with no unit has no home, and none is read
when the next change reaches the same code.

Mechanism measured (`harness_known_defects/raw_answers_v1.md`): given the old doctrine and
a project that already has the file, one reader writes a residual in the ANALYSIS and
leaves a fixed defect's line in place; the other copies the file's own example but still
writes the residual twice. Nothing tells either when to read the file or what a line is.

## Feature Vision

No feature Vision; serves `vision/project_vision.md` v10: Goal «keep understanding durable
across sessions», Core Problem (a defect seen and not written is lost), team-lead Actor
«one source of truth». Non-Goal 1: every rule below implements a v10 condition (one file
per project; fact lines; no lifecycle; fixed order; read for the place; shown only as the
file; one advisory path check). Non-Goal 3: cost below, for the owner's acceptance.

### Placement against the ruling ledger (before the prose)

EXISTS: r66 (ADMIT, v10) rules the capability; this unit implements it within r66's
words. r65 (note of v10): the residual's line moves from the design document to the
register. r33: a `topics/` marked claim keeps its home (stated in `memory.md`). No new row.

## Use Cases / User Needs

- **UC1 (owner)** — a defect the owner reports, or one any change sees and does not fix,
  is written once and not lost; nothing asks the owner about it.
- **UC2 (agent, next change)** — an L2/L3 change reaching a place with a known defect
  knows it at orientation and applies `review.md` §Receiving to it.
- **UC3 (owner)** — no list, count or suggestion of "what to fix next" ever appears.

## Functional Spec

- **FS1** — When a change finds a defect it does not fix (a residual, or seen in passing),
  at any level, or the owner reports one: one line in `audit/known_defects.md`, no question.
- **FS2** — Line: `` - `path` - observed behaviour - evidence - found by <unit>, <date> ``;
  owner report: its own evidence; security: place, kind, pointer, never evidence; no
  priority, status, id, name, date due, urgency; no path: place as reported, after paths;
  sorted by path, appended within one.
- **FS3** — Reading owed at L2/L3 during orientation for files the change modifies or
  reaches; otherwise only to write/correct/delete or answer the owner on a named place;
  never list, relay, offer, or open a unit unasked. L1: read only to write.
- **FS4** — The fixing change deletes the line and says so (analysis, or reply); proved
  wrong (owner's documented intended behaviour included) deletes it; correction restates.
- **FS5** — `check` notes (advisory, never a failure) a line whose path no longer exists,
  naming the path only; no count, age or content.
- **FS6** — `review.md`: the residual is a register line; the design presentation lists
  the register lines the unit added. The code-lens ANALYSIS loses `## Declared residuals`.
- Acceptance: replay C1-C4 (`harness_known_defects/CRITERIA.md`).

## Interface Contract

Surfaces: `audit/known_defects.md`; the doctrine at orientation and at review; `check`'s
notes; the design presentation and the reply.
- **UC2 flow** — orientation → lines for the change's files → reached defect → §Receiving
  → fix → line deleted, said in one line.
- **Feedback** — the owner sees each residual at the design presentation, each deletion
  in the analysis or reply, each orphan path as a `check` note. Idiom reused: advisories.

## Capability Ledger

| Capability | Ruling | Where |
|---|---|---|
| Residual line (F-106) | EXISTS, moved | `review.md` §Receiving |
| Advisory notes in `check` | EXISTS, reused | `sdlc_core.py` `cmd_validate` advisories |
| Orientation reading of project memory | EXISTS, extended | `memory.md` |
| Register file, reading duty, path check | MISSING | searched `memory.md`, `review.md`, `SKILL.md` (x4), `templates.md`, `sdlc_core.py` (defect, register, residual): none; closed by FS1-FS6 |

## Guide check
- No guide covers defect records (`GUIDE_skill_family_changes.md`: copies count once).

## Impact

| Path | Change | Why |
|---|---|---|
| `skills/agentic-sdlc-skill/memory.md` | ADD §Known defects | owning definition, lens-neutral (shared) |
| `skills/agentic-sdlc-skill/review.md` | MODIFY residual bullet, presentation sentence | FS6 (shared) |
| `skills/agentic-sdlc-skill/templates.md` | MODIFY remove `## Declared residuals` | FS6, code lens |
| `SKILL.md` of the four lenses | ADD one write-index row each (course: its two-column form) | write index |
| `skills/agentic-sdlc-skill/scripts/sdlc_core.py` | ADD `known_defect_missing_paths`, `known_defect_advisories`; call in `cmd_validate` | FS5 (shared) |
| `skills/agentic-sdlc-skill/scripts/test_skill_invariants.py` | ADD F107 class; MODIFY F106 anchors (residual text moved) | guard (shared) |
| `distributions/*/skills/*/` copies of the four shared files; four `shared_manifest.json` | identical copies; regenerated | counted once |
| `ai_docs/strategic/skill_family_agent_workflows.md` | MODIFY the F-106 passage | derived document |
| `CHANGELOG.md` + three distribution CHANGELOGs | one line, Unreleased | release notes |
| `ai_docs/solutions/harness_known_defects/`, `E2E_TEST_`/`MERGE_REVIEW_known_defects.md` | ADD | probe; closure |
| hooks, session orientation, `docs_site`, `index`/`recall` | checked, not edited | none reads or lists the register; the site renders it as one document |
| other analyses' "declared residual" (generic sense: a unit's own accepted risk) | checked, not edited | not a pre-existing defect; the register takes F-106's sense only |

### Preservation constraints

| Id | Symbol | Consumers | Must stay true |
|---|---|---|---|
| P1 | `cmd_validate` exit code | CI, `check` | the new note never changes rc, not even `--strict` |
| P2 | session orientation hook output | every session | carries nothing from the register |
| P3 | F-106 rule (`review.md` §Receiving) | every review | reach rule unchanged; only the residual's home moves |

## Security and Threat Model

- **T1 — the register discloses an unfixed vulnerability.** FS2: security lines carry
  place, kind and a pointer, never evidence.
- **T2 — the register becomes a backlog.** FS3: read only for the change's own files;
  never listed, relayed or offered; FS5 reports paths only. The v10 conditions are the
  guard; the replay probes C2.
- **T3 — a missing path silently deletes a live defect.** FS4/FS5: a missing path proves
  nothing; the owner is asked.
- **T4 — the check's path escapes the project.** `known_defect_missing_paths` only tests
  existence of `base / rel`; it reads and writes nothing there.

## Action Plan

1. Replay red on old (done); doctrine and check drafted; replay on new; design review
   (later rounds to the same reviewer); owner's approval of the design and its cost.
2. Distribution copies, manifests, batteries, CHANGELOG; closure (E2E, closure review,
   MERGE_REVIEW, mark, index, check).

## Test Strategy

- Replay (`harness_known_defects/`, C1-C4): red on old, green on new.
- `test_skill_invariants.py` F107 (doctrine anchors, write index, the check on a fixture,
  no register no note); F106 updated; full battery in four trees; `check`.

## Diary

- 2026-11-21 — Opened (R1); Vision v10 approved (R5); design answers R6. Replay old: both
  readers red on C4, one each on C1 and C3.
