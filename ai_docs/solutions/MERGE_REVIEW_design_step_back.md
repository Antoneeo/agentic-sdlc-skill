---
feature: F-118
analysis: ANALYSIS_design_step_back.md
base: main
---
# Merge review: A step back on the whole design

## Purpose
At L3, when the requirements change after a design's first draft, a design review fails
again, or the circuit breaker stops, the agent asks itself whether it would build the
design the way it is being built, judging the result and not the history (REQUEST R1, R5).
An independent review checks that reflection; on a no the owner hears what went wrong, why
and how to put it right, and decides (R6, R7). Its purpose: get back on track after a loss
of focus and converge where the work was diverging (R12). All four skills (R3).

## What to review
# Review map -- 46 files against main (merge-base e473988956e1)

| Path | Status | +/- | Class | What to do |
|---|---|---|---|---|
| `README.md` | M | +1/-0 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/elicitation.md` | M | +1/-1 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/review.md` | M | +55/-2 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/scripts/shared_manifest.json` | M | +2/-2 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/scripts/test_skill_invariants.py` | M | +83/-1 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/elicitation.md` | M | +1/-1 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/review.md` | M | +55/-2 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/scripts/shared_manifest.json` | M | +2/-2 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/scripts/test_skill_invariants.py` | M | +83/-1 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/templates.md` | M | +2/-2 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/elicitation.md` | M | +1/-1 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/review.md` | M | +55/-2 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/scripts/shared_manifest.json` | M | +2/-2 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/scripts/test_skill_invariants.py` | M | +83/-1 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/templates.md` | M | +2/-2 | REVIEW | review |
| `skills/agentic-sdlc-skill/debugging.md` | M | +1/-1 | REVIEW | review |
| `skills/agentic-sdlc-skill/elicitation.md` | M | +3/-1 | REVIEW | review |
| `skills/agentic-sdlc-skill/evals/scenarios/design_step_back_on_signal.md` | A | +20/-0 | REVIEW | review |
| `skills/agentic-sdlc-skill/evals/scenarios/design_step_back_still_fits.md` | A | +19/-0 | REVIEW | review |
| `skills/agentic-sdlc-skill/review.md` | M | +55/-2 | REVIEW | review |
| `skills/agentic-sdlc-skill/scripts/shared_manifest.json` | M | +2/-2 | REVIEW | review |
| `skills/agentic-sdlc-skill/scripts/test_skill_invariants.py` | M | +83/-1 | REVIEW | review |
| `skills/agentic-sdlc-skill/templates.md` | M | +2/-2 | REVIEW | review |
| `ai_docs/audit/known_defects.md` | M | +1/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/solutions/ANALYSIS_design_step_back.md` | A | +265/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/solutions/E2E_TEST_design_step_back.md` | A | +62/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/solutions/MERGE_REVIEW_design_step_back.md` | A | +43/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/strategic/existing_features.md` | M | +1/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/strategic/skill_family_agent_workflows.md` | M | +1/-1 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/vision/rulings.md` | M | +1/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/audit/HANDOFF_design_step_back.md` | A | +13/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/audit/requests/REQUEST_design_step_back.md` | A | +77/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/audit/reviews/REVIEW_LOG.md` | M | +2/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_design_step_back/DEMO.md` | A | +114/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_design_step_back/REPLAY.md` | A | +76/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_design_step_back/REPLAY_OUTPUTS.md` | A | +137/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_design_step_back/doctrine_new/debugging.md` | A | +118/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_design_step_back/doctrine_new/review.md` | A | +728/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_design_step_back/doctrine_old/debugging.md` | A | +118/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_design_step_back/doctrine_old/review.md` | A | +675/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_design_step_back/fixture/ai_docs/audit/requests/REQUEST_kb_site.md` | A | +104/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_design_step_back/fixture/ai_docs/audit/reviews/REVIEW_LOG.md` | A | +24/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_design_step_back/fixture/ai_docs/solutions/ANALYSIS_kb_site.md` | A | +608/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/audit/handoff.md` | M | +1/-0 | GENERATED | skip; rewritten by `index` (a CLEAN `check` proves it) or, for SHADOW_ mirrors, exported from devPNT |
| `ai_docs/memory/INDEX.md` | M | +6/-3 | GENERATED | skip; rewritten by `index` (a CLEAN `check` proves it) or, for SHADOW_ mirrors, exported from devPNT |
| `ai_docs/strategic/features_history.md` | M | +1/-0 | GENERATED | skip; rewritten by `index` (a CLEAN `check` proves it) or, for SHADOW_ mirrors, exported from devPNT |

Totals: REVIEW 23 files (+613/-31); DESIGN 7 files (+374/-1); EVIDENCE 13 files (+2794/-0); GENERATED 3 files (+8/-3)

Start from `skills/agentic-sdlc-skill/review.md` §When a review is due, the paragraph
"A step back on the whole design": it is the whole rule. The other three `review.md` copies
are byte-identical (`test_drift`).

## Already verified
- Demo confirmed by the owner (R8); signals (R9), cost (R10), design approved (R13).
- Design review (Opus): FAIL, FAIL, PASS; the two R13 additions were reviewed at closure.
- Closure review (Opus): PASS with 9 WARN, corrected; scoped re-review PASS with 2 WARN,
  corrected.
- Behaviour, one agent per text: on the F-072 case and two scenarios today's text runs no
  step back; the new one runs it, judges F-072 "no" from the specification's content, and
  on the other scenario "yes" with no question to the owner.
- Tests: `F118_DesignStepBack` red on today's text, green on the new; batteries code 1003,
  course 1004, kb 1551, mkt 1014, all OK.

## Your judgement
- The ceremony cost of r86, accepted in R10: per step back, the reflection, its deep review
  (up to 3 rounds), one Diary entry, on a no one question; 3.7 KB more in `review.md`. No
  frequency figure exists for the requirements signal.
- Residuals: no scenario for the circuit breaker or for a non-code lens beyond E2E S5; one
  run per text; one agent announced its verdict before the reflection's review returned
  (`audit/known_defects.md`).

## After the merge
Run `E2E_TEST_design_step_back.md` on a real L3 unit. No release unless you ask for one.
