---
feature: F-109
analysis: ANALYSIS_module_export.md
base: main
---
# Merge review: a module of knowledge

## Purpose

`export` can now select a software feature (`--features`), carries only the guides that
pertain to what leaves, marks the ones the module needs and names what stays; a module
meant for someone else gets a name, a version and a guide, and is checked blind before it
is sent. On import a named module is remembered in a generated register: a topic whose
name the receiver uses waits and is placed by the agent on the person's answer; any claim
can be asked its origin; a module can be sealed, updated by a later version and removed.
Claims the receiver already held are never changed or removed (REQUEST R1-R21; design
approved R17; ANALYSIS Objective; ADR_2026-12-03_module_landing.md).

## What to review

# Review map -- 55 files against main (merge-base 01ba65ab2ad7)

| Path | Status | +/- | Class | What to do |
|---|---|---|---|---|
| `CHANGELOG.md` | M | +23/-0 | REVIEW | review |
| `README.md` | M | +1/-0 | REVIEW | review |
| `distributions/course-creator/CHANGELOG.md` | M | +23/-0 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/guides.md` | M | +5/-1 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/memory.md` | M | +112/-0 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/review.md` | M | +1/-0 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/scripts/knowledge.py` | M | +2282/-44 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/scripts/sdlc_core.py` | M | +199/-4 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/scripts/shared_manifest.json` | M | +5/-5 | REVIEW | review |
| `distributions/kb-agentic-skill/CHANGELOG.md` | M | +23/-0 | REVIEW | review |
| `distributions/kb-agentic-skill/README.md` | M | +1/-1 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/SKILL.md` | M | +1/-1 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/guides.md` | M | +5/-1 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/memory.md` | M | +112/-0 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/portability.md` | M | +152/-6 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/reconciliation.md` | M | +9/-0 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/review.md` | M | +1/-0 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/scripts/knowledge.py` | M | +2282/-44 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/scripts/sdlc_core.py` | M | +199/-4 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/scripts/shared_manifest.json` | M | +5/-5 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/scripts/test_claim_ledger.py` | M | +2936/-7 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/taxonomy.md` | M | +6/-0 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/CHANGELOG.md` | M | +23/-0 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/guides.md` | M | +5/-1 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/memory.md` | M | +112/-0 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/review.md` | M | +1/-0 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/scripts/knowledge.py` | M | +2282/-44 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/scripts/sdlc_core.py` | M | +199/-4 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/scripts/shared_manifest.json` | M | +5/-5 | REVIEW | review |
| `skills/agentic-sdlc-skill/guides.md` | M | +5/-1 | REVIEW | review |
| `skills/agentic-sdlc-skill/memory.md` | M | +112/-0 | REVIEW | review |
| `skills/agentic-sdlc-skill/review.md` | M | +1/-0 | REVIEW | review |
| `skills/agentic-sdlc-skill/scripts/knowledge.py` | M | +2282/-44 | REVIEW | review |
| `skills/agentic-sdlc-skill/scripts/sdlc_core.py` | M | +199/-4 | REVIEW | review |
| `skills/agentic-sdlc-skill/scripts/shared_manifest.json` | M | +5/-5 | REVIEW | review |
| `ai_docs/architecture/ADR_2026-12-03_module_landing.md` | A | +83/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/audit/audit_plan.md` | M | +3/-3 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/audit/handoff.md` | M | +1/-1 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/audit/known_defects.md` | A | +11/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/solutions/ANALYSIS_module_export.md` | A | +1110/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/solutions/E2E_TEST_module_export.md` | A | +260/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/solutions/MERGE_REVIEW_module_export.md` | A | +91/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/strategic/architecture.md` | M | +1/-1 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/strategic/skill_family_agent_workflows.md` | M | +9/-1 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/vision/rulings.md` | M | +12/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/audit/requests/REQUEST_module_export.md` | A | +464/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/audit/reviews/REVIEW_LOG.md` | M | +11/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_module_export/links.py` | A | +43/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_module_export/probe.sh` | A | +368/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_module_export/replay/CRITERIA.md` | A | +109/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_module_export/replay/RESULTS.md` | A | +69/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_module_export/replay/build_replay.py` | A | +240/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/INDEX.md` | M | +1/-0 | GENERATED | skip; rewritten by `index` (a CLEAN `check` proves it) or, for SHADOW_ mirrors, exported from devPNT |
| `ai_docs/memory/INDEX.md` | M | +7/-3 | GENERATED | skip; rewritten by `index` (a CLEAN `check` proves it) or, for SHADOW_ mirrors, exported from devPNT |
| `ai_docs/strategic/features_history.md` | M | +1/-0 | GENERATED | skip; rewritten by `index` (a CLEAN `check` proves it) or, for SHADOW_ mirrors, exported from devPNT |

Totals: REVIEW 35 files (+13614/-231); DESIGN 10 files (+1581/-6); EVIDENCE 7 files (+1304/-0); GENERATED 3 files (+9/-3)

The judged change: `scripts/knowledge.py` (export selection, module guide, register,
`imported place|origin|remove`, seal in `graph`, update) and `scripts/sdlc_core.py`
(`record applies=`, orientation lines) in the code package; `memory.md` (the export and
import steps, the blind check's block), `guides.md`, one line of `review.md`; in the
knowledge package also `portability.md`, `taxonomy.md`, `reconciliation.md`, `SKILL.md`
and `test_claim_ledger.py` (the `TL_F109_*` classes); rulings r68-r79; the two README
bullets; the CHANGELOG lines. `knowledge.py`, `sdlc_core.py`, `memory.md`, `guides.md`
and `review.md` in the three distributions are byte-identical copies; manifests generated.

## Already verified

- Design: reviewed before implementation and approved by the owner (R17); rows in
  `audit/reviews/REVIEW_LOG.md`.
- Each increment closed by an independent review of its diff, four rows of 2026-12-02 and
  2026-12-03: increments 1 and 2, then increment 3 in two parts, each FAIL -> PASS WITH
  WARNINGS in two rounds, the blockers fixed and the residuals declared.
- Doctrine replays, criteria committed before the runs (`77399f1`), thirteen fresh agents,
  1.58.0's text against this one (`harness_module_export/replay/RESULTS.md`). Red under
  1.58.0 and green now: AC12, AC13, AC31, AC33, AC36, AC41's placing. One run per cell.
- Closure review of the closure documents and of the replay judgements: FAIL -> PASS in
  three rounds, the same reviewer; it re-judged every replay cell from the raw answers
  and agreed with each (REVIEW_LOG, row of 2026-12-03 for the unit closure).
- Batteries after the last change: 819 / 1372 / 835 / 825 tests OK in the four skill
  directories (the code and knowledge ones re-run by the author after the README edits,
  all four by the reviewer); clients 189 tests, 188 pass, 0 fail, 1 skipped; probe
  `after` 0 red; shared copies match the manifests; `sdlc_check.py check` CLEAN after the
  marks.

## Your judgement

- **This document** was written after the closure review, as the protocol orders: no
  reviewer has read it.
- **"Yes or unsure: require."** In the replays two agents of four marked a second guide
  as needed by that rule and a third proposed to. Whether the rule marks too many guides
  is yours to say; the text is as designed.
- **What the replays do not show.** AC21's three parts, AC22's stop after three rounds
  and its account to the person, and three of AC41's four parts came green under 1.58.0
  too: a capable agent, or the scenario, produced them without the new text.
- **The blind check's "the block and nothing else".** Both exporting agents added two
  lines to it (the validator's path, where to make the throwaway project). The checkers
  had been told to load no installed skill; with one installed the block may be enough.
  Not verified.
- **Nothing was replayed for a sealed import, a sealed claim, an update or a removal**
  (E2E S16-S20): what the agent says there has been read by no one. The E2E script has
  not been run by a person.
- **Four criteria legs have no automated test**, run by hand once by a reviewer: the
  marketing package's check on a sealed claim (AC37), another module's claim blocking a
  removal (AC40), two modules carrying one claim (AC45), a 1.58.0 receiver refusing a
  sealed bundle (AC10).
- **Declared defects** (`audit/known_defects.md`, the F-109 lines): the register is
  trusted, so one edited by hand can quiet a seal or make a removal delete a receiver's
  claim or corpus file (security); placement, update and removal write, check and put
  back, and a process killed in between leaves the candidate state; a feature document
  two modules share is not replaced on update; an unnamed bundle with a duplicate id or
  a broken header line; `imported --help` omits `place`.
- **A ruling still owed**: the export's refusal of a module guide with an unterminated
  header has no row in `vision/rulings.md`; whether it needs one is yours.
- **READMEs**: the knowledge and code packages are edited; marketing and course are not
  (no feature bullet on portable knowledge to amend), against the Impact row's ×4.
- POSIX not run. The reviewers and the replay agents ran on the author's model.

## Merge notes

- Branch `claude/f109-module-export`, in the main checkout; nothing pushed.
- CHANGELOG lines sit under Unreleased in the four packages; the version bump, the
  READMEs' release notes and the tags belong to the release (`GUIDE_release.md`).
- A module that carries a feature is bundle version 3 and a sealed one version 4:
  receivers on 1.58.x refuse both, and do not see a module's guide. The release notes
  tell people who exchange modules to update first.
