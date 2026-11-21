---
feature: F-107
analysis: ANALYSIS_known_defects.md
base: main
---
# Merge review: the known-defects register

## Purpose

A defect found and not fixed, at any level, or reported by the owner, becomes one line in
`audit/known_defects.md` (path, what is wrong, evidence, where recorded, date; security:
place and kind only). At L2/L3 (E2/E3) the lines for the files a change modifies or reaches
are read at orientation and handled by the reach rule; the fixing change deletes the line.
Never listed, counted or offered. `check` notes, without failing, a line whose path is gone.
A review's declared residual moves here from the code-lens ANALYSIS. Vision v10, Non-Goal 1
(REQUEST R1-R7; ANALYSIS Objective).

## What to review

# Review map -- 52 files against 54bc03e9 (merge-base 54bc03e9047a)

| Path | Status | +/- | Class | What to do |
|---|---|---|---|---|
| `CHANGELOG.md` | M | +2/-1 | REVIEW | review |
| `distributions/course-creator/CHANGELOG.md` | M | +2/-1 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/SKILL.md` | M | +1/-0 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/memory.md` | M | +42/-0 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/review.md` | M | +6/-6 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/scripts/sdlc_core.py` | M | +47/-1 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/scripts/shared_manifest.json` | M | +4/-4 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/scripts/test_skill_invariants.py` | M | +164/-10 | REVIEW | review |
| `distributions/kb-agentic-skill/CHANGELOG.md` | M | +2/-1 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/SKILL.md` | M | +1/-0 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/memory.md` | M | +42/-0 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/review.md` | M | +6/-6 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/scripts/sdlc_core.py` | M | +47/-1 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/scripts/shared_manifest.json` | M | +4/-4 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/scripts/test_skill_invariants.py` | M | +164/-10 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/CHANGELOG.md` | M | +2/-1 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/SKILL.md` | M | +1/-0 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/memory.md` | M | +42/-0 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/review.md` | M | +6/-6 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/scripts/sdlc_core.py` | M | +47/-1 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/scripts/shared_manifest.json` | M | +4/-4 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/scripts/test_skill_invariants.py` | M | +164/-10 | REVIEW | review |
| `skills/agentic-sdlc-skill/SKILL.md` | M | +2/-1 | REVIEW | review |
| `skills/agentic-sdlc-skill/memory.md` | M | +42/-0 | REVIEW | review |
| `skills/agentic-sdlc-skill/review.md` | M | +6/-6 | REVIEW | review |
| `skills/agentic-sdlc-skill/scripts/sdlc_core.py` | M | +47/-1 | REVIEW | review |
| `skills/agentic-sdlc-skill/scripts/shared_manifest.json` | M | +4/-4 | REVIEW | review |
| `skills/agentic-sdlc-skill/scripts/test_skill_invariants.py` | M | +164/-10 | REVIEW | review |
| `skills/agentic-sdlc-skill/templates.md` | M | +0/-8 | REVIEW | review |
| `ai_docs/solutions/ANALYSIS_known_defects.md` | A | +178/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/solutions/E2E_TEST_known_defects.md` | A | +91/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/solutions/PROPOSAL_vision_v10_known_defects.md` | A | +168/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/strategic/skill_family_agent_workflows.md` | M | +2/-1 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/vision/project_vision.md` | M | +85/-4 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/vision/rulings.md` | M | +2/-1 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/audit/requests/REQUEST_known_defects.md` | A | +53/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/audit/reviews/BLIND_VISION_REVIEW_2026-07-27.md` | M | +36/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/audit/reviews/REVIEW_LOG.md` | M | +2/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_known_defects/CRITERIA.md` | A | +35/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_known_defects/RESULTS.md` | A | +29/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_known_defects/build_replay.py` | A | +80/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_known_defects/candidate.diff` | A | +410/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_known_defects/prompt_new.md` | A | +869/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_known_defects/prompt_new_v1.md` | A | +861/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_known_defects/prompt_new_v2.md` | A | +868/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_known_defects/prompt_old.md` | A | +827/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_known_defects/raw_answers_v1.md` | A | +18/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_known_defects/raw_answers_v2.md` | A | +19/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_known_defects/raw_answers_v3.md` | A | +23/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/INDEX.md` | M | +1/-1 | GENERATED | skip; rewritten by `index` (a CLEAN `check` proves it) or, for SHADOW_ mirrors, exported from devPNT |
| `ai_docs/memory/INDEX.md` | M | +6/-3 | GENERATED | skip; rewritten by `index` (a CLEAN `check` proves it) or, for SHADOW_ mirrors, exported from devPNT |
| `ai_docs/strategic/features_history.md` | M | +1/-0 | GENERATED | skip; rewritten by `index` (a CLEAN `check` proves it) or, for SHADOW_ mirrors, exported from devPNT |

Totals: REVIEW 29 files (+1065/-97); DESIGN 6 files (+526/-6); EVIDENCE 14 files (+4130/-0); GENERATED 3 files (+8/-4)

The judged change: `skills/agentic-sdlc-skill/memory.md` §Known defects; two sentences of
`review.md`; the removed `## Declared residuals` section of the code-lens `templates.md`;
one write-index row in each `SKILL.md` (course: two columns; code lens: also the L1 row);
`known_defect_missing_paths` / `known_defect_advisories` and two lines of `cmd_validate` in
`scripts/sdlc_core.py`; test classes F106 (updated) and F107; rows r65/r66 in
`ai_docs/vision/rulings.md`; the Vision v10 amendment (approved separately, R5); the
CHANGELOG lines. The distribution files are byte-identical copies; manifests generated.

## Already verified

- Replay: old text red (C1, C3, C4), new text green on all four; the corrected text replayed
  (v2 one C1 fail; v3, reading tied to the reach rule, green) (`harness_known_defects/RESULTS.md`).
- Vision v10: three blind rounds (`PROPOSAL_vision_v10_known_defects.md`); owner R5.
- Design review FAIL -> PASS (2 rounds, same reviewer resumed); owner approved design and
  ceremony cost (R7).
- Closure review PASS, 5 WARN + 1 CANNOT VERIFY, each answered (REVIEW_LOG); the fixes were
  not re-reviewed.
- Four batteries green at HEAD: 812 / 778 / 1134 / 799; shared copies match the manifests;
  `sdlc_check.py check` CLEAN.

## Your judgement

- The sentence tying the reading duty to the reach rule was added after the design PASS; the
  closure reviewer judged it, the design reviewer did not.
- A security defect seen in passing with no review keeps its evidence nowhere (v10 as written).
- Accepted limits of the advisory: a dotted token in backticks is noted as a missing path;
  a root file without "/" or "." (`Makefile`) is never checked.
- Replay answers are excerpts; criteria-before-doctrine rests on the author. POSIX not run.
- Hybrid: whether devPNT's E-ISP still expects a residual heading is unchecked (devPNT off).

## Merge notes

- Branch `feat/known-defects`, worktree `.claude/worktrees/f107-known-defects`.
- CHANGELOG lines sit under Unreleased; the F-106 line is amended there (not yet released);
  the version bump belongs to the release (`GUIDE_release.md`).
