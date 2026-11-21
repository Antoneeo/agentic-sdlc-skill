---
id: F-107
feature: Known-defects register - one line per defect found and not fixed, read for the place a change reaches, deleted by the fixing change
description: F-107 - a defect seen and not fixed had no home outside one unit's analysis; the register (Vision v10, Non-Goal 1) keeps it in one file, read at L2/L3 for the files a change reaches, with one advisory check for lines whose path is gone.
status: COMPLETED
level: L3
start_date: 2026-11-21
end_date: 2026-11-21
domain: code
---
# Feature Analysis: Known-defects register (F-107)

## Objective

Owner request (`REQUEST_finding_scope.md` R3: «un registro dei difetti noti in modo da
poter depositare un difetto senza affrontarlo subito»), split from F-106 (R4), admitted by
Vision v10 (Non-Goal 1, `REQUEST_known_defects.md` R5). A defect found outside a change
lived in that unit's ANALYSIS or a reply; one seen at L1/L2 or reported by the owner with no
unit had no home; none was read when the next change reached the same code.

Mechanism measured (`harness_known_defects/raw_answers_v1.md`): with the old doctrine and a
project that already has the file, one reader leaves a fixed defect's line in place and
records an L1 crash only in its reply; the other copies the file's own example yet writes
the residual twice. Nothing says when to read the file or what a line is.

## Feature Vision

No feature Vision; serves `vision/project_vision.md` v10: Goal «keep understanding durable
across sessions», Core Problem (a defect seen and not written is lost), the team-lead
Actor's «one source of truth». Non-Goal 1: each rule implements a v10 condition.

**Ceremony (Non-Goal 3), for the owner's acceptance** (R6 chose the duties; this states
their cost):
- **L1** — zero when no defect is seen. When one is seen and not fixed: one line (creating
  the file on first use, kept sorted by path). When an L1 fix removes a registered defect:
  deleting its line (a read of the file for that path, admitted, not owed). The L1 row now
  says so. Nothing else at L1.
- **L2/L3** — one lookup at orientation: the lines for the files the change modifies or
  reaches. A line per defect found and not fixed. The fixing change deletes the line and
  says so in one line.
- **Removed** — the code-lens ANALYSIS's conditional `## Declared residuals` section (the
  residual's line moves to the register; R6 Q2).
- **Advisory note** — a line whose path is gone is noted by `check` to whichever unit runs
  it; never a failure, never counted. Resolving it is a path correction, or, where the
  agent cannot show fixed or wrong, one question to the owner.
- **Doctrine size** (LF bytes): shared `memory.md` about +3,100 (read at orientation by
  every lens); each `SKILL.md` +330 (row) and the code-lens L1 row +100; `review.md`
  about 0; code-lens `templates.md` −572.

### Placement against the ruling ledger (before the prose)

EXISTS: r66 (ADMIT, v10) rules the capability. R6 Q2 ("Solo nel registro") narrows r65's
v10 note ("a residual is also written in the register") and r66's distinction line ("a
residual stays declared in its unit, and is also entered here"): on approval both rows
gain an owner note — "R6 Q2 (2026-11-21): the residual's line lives in the register only;
the record it points to is the review's log". r66 gains its ceremony basis (R6 Q1-Q3 and
the cost above). r33 and r38: a marked claim or a diverging declaration keeps its place.

## Use Cases / User Needs

Actors: the owner is the Vision's *Solo developer* (and *team lead*); the agent acts for
them.
- **UC1 (owner)** — a defect the owner reports, or one any change sees and does not fix,
  is written once and not lost; nothing asks the owner about it.
- **UC2 (owner, through the next change)** — a change reaching a place with a known
  defect knows it before it starts and handles it by the reach rule.
- **UC3 (owner)** — no list, count or suggestion of "what to fix next" ever appears.

## Functional Spec

- **FS1** — A defect found and not fixed by the change in hand, at any level, or reported
  by the owner and not fixed by it, is recorded once, with no question.
- **FS2** — A record states the place, the observed behaviour, the evidence, where it is
  recorded and the date; for a security defect place, kind and where recorded only; no
  priority, status, name, urgency; no-place records after placed ones.
- **FS3** — At L2/L3 the records for the change's own files are known before the change
  starts; records are read for nothing else but writing, correcting or deleting one, or
  the owner's question about a place they name; never listed, relayed or offered.
- **FS4** — The change that fixes a defect removes its record and says so; one proved
  wrong is removed; a correction restates what is still wrong.
- **FS5** — A record whose place no longer exists is noted, by place only, never as a
  failure and never counted; a missing place proves nothing.
- **FS6** — A review's residual is recorded the same way; the design presentation lists
  the findings answered as residuals from the review's own log.
- Acceptance: replay C1-C4 (`harness_known_defects/CRITERIA.md`).

## Interface Contract

Surfaces: `audit/known_defects.md`; `memory.md` at orientation and `review.md` at review;
`check`'s notes; the design presentation; the reply.
- **UC1 flow** — defect seen (or owner's words) → not fixed by the change → one line,
  sorted → the reply or analysis carries on; no question.
- **UC2 flow** — orientation → lines for the change's files → reached defect → §Receiving
  → fix → line deleted, said in one line.
- **Feedback** — residuals at the design presentation; deletions in the analysis or reply;
  orphan paths as `check` notes. Idiom reused: validator notes.

## Capability Ledger

| Capability | Ruling | Where |
|---|---|---|
| Residual line (F-106) | EXISTS, moved | `review.md` §Receiving |
| Notes in `check` | EXISTS, reused | `sdlc_core.py` `cmd_validate` |
| Orientation reading of project memory | EXISTS, extended | `memory.md` |
| Path confinement | EXISTS, reused | `sdlc_core.py` `confine_under` |
| Register file, reading duty, path check | MISSING | searched `memory.md`, `review.md`, `SKILL.md` (x4), `templates.md`, `sdlc_core.py` (defect, register, residual): none; closed by FS1-FS6 |

## Guide check
- No guide covers defect records (`GUIDE_skill_family_changes.md`: copies count once).

## Impact

| Path | Change | Why |
|---|---|---|
| `skills/agentic-sdlc-skill/memory.md` | ADD §Known defects | owning definition (shared) |
| `skills/agentic-sdlc-skill/review.md` | MODIFY residual bullet, presentation sentence | FS6 (shared) |
| `skills/agentic-sdlc-skill/templates.md` | MODIFY remove `## Declared residuals` | FS6, code lens |
| `SKILL.md` of the four lenses | ADD a write-index row (course: two columns); code lens: L1 row | write index; L1 cost |
| `skills/agentic-sdlc-skill/scripts/sdlc_core.py` | ADD `known_defect_missing_paths`, `known_defect_advisories`; `cmd_validate` prints, never counts | FS5 (shared) |
| `skills/agentic-sdlc-skill/scripts/test_skill_invariants.py` | ADD F107; MODIFY F106 anchors | guard (shared) |
| `distributions/*/skills/*/` shared copies; four `shared_manifest.json` | copies after approval; regenerated | counted once |
| `ai_docs/vision/rulings.md` | r65, r66 owner notes (placement) | ledger |
| `ai_docs/strategic/skill_family_agent_workflows.md` | MODIFY F-106 passage | derived document |
| `CHANGELOG.md` + three | F-107 line; amend F-106's Unreleased line ("in the design") | release notes |
| `ai_docs/solutions/E2E_TEST_finding_scope.md` | checked, not edited: closed unit's script; its S3/R2 now expect the register | history |
| `harness_known_defects/`, `E2E_TEST_`/`MERGE_REVIEW_known_defects.md` | ADD | probe; closure |
| hooks, `orient`, `remind`, `index`/`recall`, `docs_site` | checked, not edited: none carries the register (frontmatter-less, outside the catalogue and the site's audit list); P2 test | v10 "shown only as the file" |
| pointer files (`CLAUDE.md`, `AGENTS.md`, `GEMINI.md`, `.cursorrules`, `scripts/init.js`) | checked, not edited: "no docs" stays true, a register line is not a document | L1 wording |
| other analyses' "declared residual" (a unit's own accepted risk) | checked, not edited | not F-106's sense |
| Hybrid (`hybrid.md`, devPNT E-ISP) | checked: the register is filesystem in both modes; the old E-ISP heading is gone with the section | CV3 |

### Preservation constraints

| id | bound to | callers | must stay true | evidence |
|---|---|---|---|---|
| P1 | `skills/agentic-sdlc-skill/scripts/sdlc_core.py::cmd_validate` | `sdlc_core.py` check, entry points, `knowledge.py` | register notes never change the exit code or the advisory count, even `--strict` | F107 `test_register_notes_never_change_the_exit_code_or_the_count` |
| P2 | `skills/agentic-sdlc-skill/scripts/knowledge.py::memory_build_index` | `index`, `recall`, orientation | carries no register text | F107 `test_index_and_recall_carry_no_register_text` |
| P3 | `skills/agentic-sdlc-skill/review.md` §Receiving | every review | the reach rule is unchanged; only the residual's home moves | F106 anchors |

## Security and Threat Model

- **T1 — the register discloses an unfixed vulnerability.** FS2: place, kind and the
  review's log entry; the evidence stays in the review record.
- **T2 — the register becomes a backlog.** FS3, FS5; replay C2; no count (P1).
- **T3 — a missing path silently deletes a live defect.** FS4/FS5: proves nothing; asked.
- **T4 — the check reaches outside the project.** Absolute, `..` and UNC paths are never
  stat-ed (`confine_under`); an `OSError` skips the line; tests on both.
  Accepted limit: a dotted non-path token in backticks (`Engine.start`) is noted as a
  missing path; the doctrine keeps such tokens out of backticks, so the note marks that
  line's own defect. A root file with neither "/" nor "." (`Makefile`, `Dockerfile`) is
  never checked: a missed note, never a wrong one (closure review CV-1). Tests: absolute,
  `..`, UNC, and an `OSError` from the stat (closure review WARN-3).

## Action Plan

1. Replay red/green (done); design review, later rounds to the same reviewer; owner's
   approval of the design and the cost above. The core, tests and rows already sit on the
   branch (declared); copies to the distributions follow approval.
2. Copies, manifests, batteries, CHANGELOG; closure (E2E, closure review, MERGE_REVIEW).

## Test Strategy

- Replay (`harness_known_defects/`, C1-C4): red on old, green on new; the fixture's file
  teaches the format, so C1 (deletion) and C4 (one home) carry the discrimination.
- F107: doctrine anchors, write index, the check (paths, places, patterns, outside, UNC),
  exit code and count unchanged, index/recall silent; F106 updated; four batteries; `check`.

## Diary

- 2026-11-21 — Opened (R1); Vision v10 approved (R5); design answers R6. Replay old: both
  readers red on C4, one each on C1 and C3; new: green on all four. Design review FAIL ->
  PASS; the corrected text replayed (v2 one C1 fail; v3, the read rule tied to the reach
  rule, green on all four).
- 2026-11-21 — Design and ceremony cost approved (R7 «Approvo»); r65/r66 owner notes added;
  shared copies to the distributions.
- 2026-11-21 — Closure review PASS, 5 WARN + 1 CANNOT_VERIFY, each answered: E-level names in
  the reading rule (mkt), OSError and L1-row tests, title admitted, CHANGELOG scoped to
  L2/L3, a proved-wrong E2E scenario, the Makefile limit declared.
