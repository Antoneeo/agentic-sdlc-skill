---
feature: F-106
analysis: ANALYSIS_finding_scope.md
base: main
---
# Merge review: how far a fix reaches for a defect that predates the change

## Purpose

A review finding about a defect the product already had is now answered by what the change
does to it: reached by the change, fixed on its path and data (the rest of the product only
if evident, otherwise offered at the design presentation); unreached and evident, fixed in
the unit; otherwise one line under `Declared residuals` in the design document, listed at
the design presentation, with no question before. The reviewer marks unreached ones at most
WARN `pre-existing`. Second step of the chatPNT M168 token report (REQUEST R1-R5; ANALYSIS
Objective).

## What to review

# Review map -- 36 files against 4a00e40d (merge-base 4a00e40dd114)

| Path | Status | +/- | Class | What to do |
|---|---|---|---|---|
| `CHANGELOG.md` | M | +1/-0 | REVIEW | review |
| `distributions/course-creator/CHANGELOG.md` | M | +1/-0 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/review.md` | M | +38/-3 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/scripts/shared_manifest.json` | M | +2/-2 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/scripts/test_skill_invariants.py` | M | +50/-0 | REVIEW | review |
| `distributions/kb-agentic-skill/CHANGELOG.md` | M | +1/-0 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/review.md` | M | +38/-3 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/scripts/shared_manifest.json` | M | +2/-2 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/scripts/test_skill_invariants.py` | M | +50/-0 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/CHANGELOG.md` | M | +1/-0 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/review.md` | M | +38/-3 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/scripts/shared_manifest.json` | M | +2/-2 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/scripts/test_skill_invariants.py` | M | +50/-0 | REVIEW | review |
| `skills/agentic-sdlc-skill/review.md` | M | +38/-3 | REVIEW | review |
| `skills/agentic-sdlc-skill/scripts/shared_manifest.json` | M | +2/-2 | REVIEW | review |
| `skills/agentic-sdlc-skill/scripts/test_skill_invariants.py` | M | +50/-0 | REVIEW | review |
| `skills/agentic-sdlc-skill/templates.md` | M | +8/-0 | REVIEW | review |
| `ai_docs/audit/audit_plan.md` | M | +3/-3 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/solutions/ANALYSIS_finding_scope.md` | A | +150/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/solutions/E2E_TEST_finding_scope.md` | A | +69/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/strategic/skill_family_agent_workflows.md` | M | +7/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/vision/rulings.md` | M | +1/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/audit/requests/REQUEST_finding_scope.md` | A | +41/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/audit/reviews/REVIEW_LOG.md` | M | +2/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_finding_scope/CRITERIA.md` | A | +28/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_finding_scope/RESULTS.md` | A | +35/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_finding_scope/build_replay.py` | A | +67/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_finding_scope/candidate.diff` | A | +95/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_finding_scope/prompt_new.md` | A | +908/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_finding_scope/prompt_new_v1.md` | A | +902/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_finding_scope/prompt_old.md` | A | +875/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_finding_scope/raw_answers_v1.md` | A | +21/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_finding_scope/raw_answers_v2.md` | A | +20/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_finding_scope/raw_answers_v3.md` | A | +28/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/memory/INDEX.md` | M | +4/-2 | GENERATED | skip; rewritten by `index` (a CLEAN `check` proves it) or, for SHADOW_ mirrors, exported from devPNT |
| `ai_docs/strategic/features_history.md` | M | +1/-0 | GENERATED | skip; rewritten by `index` (a CLEAN `check` proves it) or, for SHADOW_ mirrors, exported from devPNT |

Totals: REVIEW 17 files (+372/-20); DESIGN 5 files (+230/-3); EVIDENCE 12 files (+3022/-0); GENERATED 2 files (+5/-2)

The judged change is small: `skills/agentic-sdlc-skill/review.md` (§Receiving rule, one
severity line, the design-presentation sentence, the Scope-creep anti-pattern), the
code-lens `templates.md` section `## Declared residuals`, the test class
`F106_FindingScope`, row r65 in `ai_docs/vision/rulings.md`, one passage in
`ai_docs/strategic/skill_family_agent_workflows.md`, the CHANGELOG line. The distribution
files are byte-identical copies; the manifests are generated; the other lenses'
`templates.md` are deliberately untouched.

## Already verified

- Replay: old text red on C2, C3, C4 for both readers; new text green on all four, rerun on
  v2 after the design review noticed the examples matched the fixture
  (`harness_finding_scope/RESULTS.md`).
- New test fails on the base doctrine (3 failures, 1 error), passes on the new; lens guard
  skips the template check outside the code lens. Invariants OK in four trees at HEAD.
- Shared copies identical to the manifests (sha256); `sdlc_check.py check` CLEAN.
- Design review FAIL -> FAIL -> PASS (3 rounds) and closure review PASS (provisional) ->
  PASS (2 rounds), later rounds on the same reviewer resumed (REVIEW_LOG).
- Owner approved the design and its ceremony cost (REQUEST R5).

## Your judgement

- Whether "the same fix for the rest of the product is taken too when it is itself evident"
  is the reading of R2 «buon senso» you want.
- The residuals live in each unit's design document until the known-defects register (R4)
  exists; recall is the only cross-unit view.
- FS4 (the reviewer's `pre-existing` marking) has no replay probe, only the invariant test.
- Hybrid: whether devPNT's E-ISP takes a `Declared residuals` heading is unchecked (devPNT off).
- The replay answers are excerpts, and criteria-before-doctrine rests on the author.

## Merge notes

- Branch `feat/finding-scope`, worktree `.claude/worktrees/f106-finding-scope`.
- CHANGELOG lines sit under Unreleased; the version bump belongs to the release
  (`GUIDE_release.md`).
- The next unit (known-defects register, Vision amendment first) changes FS3's destination.
