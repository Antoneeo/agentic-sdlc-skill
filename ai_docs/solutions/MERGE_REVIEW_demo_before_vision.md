---
feature: F-116
analysis: ANALYSIS_demo_before_vision.md
base: main
---
# Merge review: A demo after the Vision interview

## Purpose
For a new feature, the agent asks whether to prepare a demo of how it could work. The demo
shows how it understood the request, and the Vision is corrected before building (REQUEST
R3, R4, R9, R10, R11). Code skill only (R6).

## What to review
# Review map -- 17 files against main (merge-base 4842bcdcdfb7)

| Path | Status | +/- | Class | What to do |
|---|---|---|---|---|
| `README.md` | M | +1/-0 | REVIEW | review |
| `skills/agentic-sdlc-skill/SKILL.md` | M | +2/-0 | REVIEW | review |
| `skills/agentic-sdlc-skill/elicitation.md` | M | +36/-2 | REVIEW | review |
| `skills/agentic-sdlc-skill/evals/scenarios/demo_shown_before_building.md` | A | +18/-0 | REVIEW | review |
| `skills/agentic-sdlc-skill/scripts/test_demo.py` | A | +78/-0 | REVIEW | review |
| `ai_docs/audit/audit_plan.md` | M | +2/-2 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/audit/handoff.md` | M | +1/-1 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/solutions/ANALYSIS_demo_before_vision.md` | A | +247/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/solutions/E2E_TEST_demo_before_vision.md` | A | +49/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/solutions/MERGE_REVIEW_demo_before_vision.md` | A | +36/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/strategic/existing_features.md` | M | +1/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/strategic/skill_family_agent_workflows.md` | M | +3/-1 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/vision/rulings.md` | M | +1/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/audit/requests/REQUEST_demo_before_vision.md` | A | +77/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/audit/reviews/REVIEW_LOG.md` | M | +4/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/memory/INDEX.md` | M | +6/-3 | GENERATED | skip; rewritten by `index` (a CLEAN `check` proves it) or, for SHADOW_ mirrors, exported from devPNT |
| `ai_docs/strategic/features_history.md` | M | +1/-0 | GENERATED | skip; rewritten by `index` (a CLEAN `check` proves it) or, for SHADOW_ mirrors, exported from devPNT |

Totals: REVIEW 5 files (+135/-2); DESIGN 8 files (+340/-4); EVIDENCE 2 files (+81/-0); GENERATED 2 files (+7/-3)

Start from `skills/agentic-sdlc-skill/elicitation.md` §The demo: it is the whole rule.

## Already verified
- Vision: blind check (Fable) PASS-conditional, answered in wording; approved by the owner, R11.
- Design review (Fable): PASS with 10 WARN, corrected; scoped re-review PASS. Design approved
  under delegation, R12.
- Closure review (Opus): PASS with 4 WARN, corrected; scoped re-review PASS.
- Behavior, one Opus agent per text: today's skill offers no demo; the new one asks, and on a
  yes builds a page to try outside the product's code, names five guesses, asks what came out
  and keeps the Vision's approval apart.
- Tests: see the Diary of the ANALYSIS for the battery on the final text.

## Your judgement
- The ceremony cost of r84: one question per new feature; on a yes, the demo and one question
  on what came out; about 2.4 KB more to read in `elicitation.md`, below L3 included.
- Residuals: no agent run exercised the correction of the Vision and the question asked
  again (E2E S3); one run per text, not a measured rate.

## After the merge
Run `E2E_TEST_demo_before_vision.md` on a real new feature. No release: the owner set it
aside (2026-12-20).
