---
feature: F-110
analysis: ANALYSIS_capability_wide_view.md
base: main
---
# Merge review: the capability verdict with the wide view (increment 1)

## Purpose
Fight myopia in reuse decisions: before designing, the agent gathers every guide and producer of a
capability, design stays with the owning session, and no work stops without an owner's choice
(ANALYSIS §Objective; Vision Goal "keep understanding durable", Core Problem). Increment 2 is not here.

## What to review
# Review map -- 110 files against main (merge-base 94763c585116)

| Path | Status | +/- | Class | What to do |
|---|---|---|---|---|
| `CHANGELOG.md` | M | +10/-0 | REVIEW | review |
| `distributions/course-creator/CHANGELOG.md` | M | +7/-0 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/dispatch.md` | M | +17/-1 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/guides.md` | M | +8/-3 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/review.md` | M | +7/-0 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/scripts/shared_manifest.json` | M | +5/-5 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/scripts/test_skill_invariants.py` | M | +74/-0 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/vision.md` | M | +30/-15 | REVIEW | review |
| `distributions/kb-agentic-skill/CHANGELOG.md` | M | +7/-0 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/dispatch.md` | M | +17/-1 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/guides.md` | M | +8/-3 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/review.md` | M | +7/-0 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/scripts/shared_manifest.json` | M | +5/-5 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/scripts/test_skill_invariants.py` | M | +74/-0 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/templates.md` | M | +8/-6 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/vision.md` | M | +30/-15 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/CHANGELOG.md` | M | +7/-0 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/dispatch.md` | M | +17/-1 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/guides.md` | M | +8/-3 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/review.md` | M | +7/-0 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/scripts/shared_manifest.json` | M | +5/-5 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/scripts/test_skill_invariants.py` | M | +74/-0 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/vision.md` | M | +30/-15 | REVIEW | review |
| `package.json` | M | +1/-0 | REVIEW | review |
| `skills/agentic-sdlc-skill/SKILL.md` | M | +4/-2 | REVIEW | review |
| `skills/agentic-sdlc-skill/architect.md` | M | +29/-8 | REVIEW | review |
| `skills/agentic-sdlc-skill/coordination.md` | M | +53/-6 | REVIEW | review |
| `skills/agentic-sdlc-skill/dispatch.md` | M | +17/-1 | REVIEW | review |
| `skills/agentic-sdlc-skill/guides.md` | M | +8/-3 | REVIEW | review |
| `skills/agentic-sdlc-skill/method.md` | A | +242/-0 | REVIEW | review |
| `skills/agentic-sdlc-skill/review.md` | M | +7/-0 | REVIEW | review |
| `skills/agentic-sdlc-skill/scripts/sdlc_check.py` | M | +1/-1 | REVIEW | review |
| `skills/agentic-sdlc-skill/scripts/shared_manifest.json` | M | +5/-5 | REVIEW | review |
| `skills/agentic-sdlc-skill/scripts/test_skill_invariants.py` | M | +74/-0 | REVIEW | review |
| `skills/agentic-sdlc-skill/templates.md` | M | +15/-9 | REVIEW | review |
| `skills/agentic-sdlc-skill/vision.md` | M | +30/-15 | REVIEW | review |
| `ai_docs/audit/audit_plan.md` | M | +3/-3 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/audit/known_defects.md` | M | +1/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/solutions/ANALYSIS_capability_wide_view.md` | A | +436/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/solutions/DRAFT_method_summary.md` | A | +248/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/solutions/E2E_TEST_capability_wide_view.md` | A | +66/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/vision/project_vision.md` | M | +40/-4 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/vision/rulings.md` | M | +1/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/audit/HANDOFF_capability_wide_view.md` | A | +21/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/audit/requests/ORIGIN_capability_wide_view_eclosion_report.md` | A | +39/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/audit/requests/REQUEST_capability_wide_view.md` | A | +162/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/audit/reviews/BLIND_VISION_REVIEW_2026-07-27.md` | M | +16/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/audit/reviews/REVIEW_LOG.md` | M | +8/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_capability_wide_view/CRITERIA.md` | A | +26/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_capability_wide_view/CRITERIA_v2.md` | A | +17/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_capability_wide_view/PROMPT.md` | A | +15/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_capability_wide_view/PROMPT_v2.md` | A | +12/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_capability_wide_view/RESULTS.md` | A | +61/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_capability_wide_view/fixture/TASK.md` | A | +6/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_capability_wide_view/fixture/ai_docs/audit/audit_plan.md` | A | +7/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_capability_wide_view/fixture/ai_docs/reference/GUIDE_files.md` | A | +31/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_capability_wide_view/fixture/ai_docs/reference/GUIDE_workflow_run.md` | A | +14/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_capability_wide_view/fixture/ai_docs/reference/INDEX.md` | A | +6/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_capability_wide_view/fixture/ai_docs/strategic/architecture.md` | A | +11/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_capability_wide_view/fixture/ai_docs/vision/project_vision.md` | A | +7/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_capability_wide_view/fixture/app/chat/tools.py` | A | +6/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_capability_wide_view/fixture/app/files/upload.py` | A | +14/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_capability_wide_view/fixture/app/knowledge/engine.py` | A | +18/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_capability_wide_view/fixture/app/workflow/run.py` | A | +12/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_capability_wide_view/fixture/app/workflow/run_table.py` | A | +5/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_capability_wide_view/fixture_v2/BRIEF.md` | A | +12/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_capability_wide_view/fixture_v2/ai_docs/audit/audit_plan.md` | A | +10/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_capability_wide_view/fixture_v2/ai_docs/reference/GUIDE_billing.md` | A | +8/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_capability_wide_view/fixture_v2/ai_docs/reference/GUIDE_files.md` | A | +32/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_capability_wide_view/fixture_v2/ai_docs/reference/GUIDE_workflow_run.md` | A | +14/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_capability_wide_view/fixture_v2/ai_docs/reference/GUIDE_workflow_steps.md` | A | +10/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_capability_wide_view/fixture_v2/ai_docs/reference/INDEX.md` | A | +8/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_capability_wide_view/fixture_v2/ai_docs/strategic/architecture.md` | A | +13/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_capability_wide_view/fixture_v2/ai_docs/vision/project_vision.md` | A | +7/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_capability_wide_view/fixture_v2/app/billing/report.py` | A | +5/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_capability_wide_view/fixture_v2/app/chat/session.py` | A | +15/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_capability_wide_view/fixture_v2/app/chat/tools.py` | A | +10/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_capability_wide_view/fixture_v2/app/files/storage.py` | A | +9/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_capability_wide_view/fixture_v2/app/files/upload.py` | A | +17/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_capability_wide_view/fixture_v2/app/knowledge/engine.py` | A | +18/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_capability_wide_view/fixture_v2/app/notifications/digest.py` | A | +5/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_capability_wide_view/fixture_v2/app/shared_spaces/space.py` | A | +7/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_capability_wide_view/fixture_v2/app/workflow/compiler.py` | A | +8/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_capability_wide_view/fixture_v2/app/workflow/run.py` | A | +12/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_capability_wide_view/fixture_v2/app/workflow/run_table.py` | A | +5/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_capability_wide_view/fixture_v2/app/workflow/steps.py` | A | +10/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_capability_wide_view/fixture_v2/app/workflow/summary.py` | A | +6/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_capability_wide_view/fs15/CRITERIA.md` | A | +9/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_capability_wide_view/fs15/INTERVIEW.md` | A | +4/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_capability_wide_view/fs15/PROMPT.md` | A | +7/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_capability_wide_view/fs15/PROPOSAL.md` | A | +2/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_capability_wide_view/fs15/RESULTS.md` | A | +18/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_capability_wide_view/fs15/VISION_fixture.md` | A | +19/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_capability_wide_view/fs15/new/vision.md` | A | +363/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_capability_wide_view/fs15/new/vision_template.md` | A | +104/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_capability_wide_view/fs15/old/vision.md` | A | +349/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_capability_wide_view/fs15/old/vision_template.md` | A | +102/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_capability_wide_view/raw_v1/old1_OUT.md` | A | +34/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_capability_wide_view/raw_v1/old2_OUT.md` | A | +38/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_capability_wide_view/raw_v1/old3_OUT.md` | A | +33/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_capability_wide_view/raw_v2/old1_OUT.md` | A | +53/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_capability_wide_view/raw_v2/old2_OUT.md` | A | +40/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_capability_wide_view/raw_v2/old3_OUT.md` | A | +37/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_capability_wide_view/raw_v2new/run1.md` | A | +32/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_capability_wide_view/raw_v2new/run2.md` | A | +45/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_capability_wide_view/raw_v2new/run3.md` | A | +40/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/INDEX.md` | M | +1/-1 | GENERATED | skip; rewritten by `index` (a CLEAN `check` proves it) or, for SHADOW_ mirrors, exported from devPNT |
| `ai_docs/audit/handoff.md` | M | +2/-1 | GENERATED | skip; rewritten by `index` (a CLEAN `check` proves it) or, for SHADOW_ mirrors, exported from devPNT |
| `ai_docs/memory/INDEX.md` | M | +5/-2 | GENERATED | skip; rewritten by `index` (a CLEAN `check` proves it) or, for SHADOW_ mirrors, exported from devPNT |
| `ai_docs/strategic/features_history.md` | M | +1/-0 | GENERATED | skip; rewritten by `index` (a CLEAN `check` proves it) or, for SHADOW_ mirrors, exported from devPNT |

Totals: REVIEW 36 files (+948/-128); DESIGN 7 files (+795/-7); EVIDENCE 63 files (+2084/-0); GENERATED 4 files (+9/-4)

## Already verified
- Design review: REVIEW_LOG rounds 1 FAIL, 2 PASS, 3 FAIL at the cap (B1 settled at the Vision: v11 and r80).
- Vision v11: blind round 14, three rounds (PASS-conditional, PASS, PASS); owner approval R32.
- Owner design approval and cost: REQUEST R33.
- Replays: v2 old 1 red of 3, new green 3/3; FS15 old 3/3 green, new 3/3 green (`harness_capability_wide_view/RESULTS.md`).
- Closure review: round 1 FAIL (1 BLOCK, 12 WARN), round 2 PASS (REVIEW_LOG, 2026-12-05).
- Suites at c1854e6f: code 823, KB 1342, marketing 806, course 784 passed, 0 failed; invariants 145/118/118/115; 37 shared files identical; `check` CLEAN after re-mark.

## Your judgement
- W9 closed (R34): `SKILL.md`, loaded every session, trimmed from +714 to +352 bytes, under the about 400 accepted in R33; the FS1 evidence list now points to `architect.md` §2, the FS4 measurement stays in the ANALYSIS. Code suite 823 passed after the trim.
- Weak evidence: the field failure reproduced in 1 of 3 old runs only; FS15's replay shows no harm, not need (kept on R28).
- Deviation: none from the approved design.
- Owed: merge into main; release (later, with increment 2 or alone).

## Merge notes
Generated files (`INDEX.md`, `memory/INDEX.md`, `audit/handoff.md`): regenerate with `index`, never resolve by hand. After a squash or rebase merge, re-mark on main. E2E script: `solutions/E2E_TEST_capability_wide_view.md`.
