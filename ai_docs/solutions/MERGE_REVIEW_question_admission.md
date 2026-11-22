---
feature: F-108
analysis: ANALYSIS_question_admission.md
base: main
---
# Merge review: a question is admitted by the Vision before it is asked

## Purpose

At L3 (marketing: E3) under an approved Vision, a question the agent originates is asked
before the design only when the Vision's own admission test admits the decision it blocks
(with none: its rules, Benefit and Success Signals), or it stops a threat the change opens.
Any other is named in one line at the design presentation (later: the closure message);
scope the agent proposes is held even when worded as an approval. Mandated stops, the owner
interview and owner-raised Vision conflicts are asked as before. A bulk "yes, all" to the
agent's recommendations is a source (`vision.md` §8) only as far as that test admits. Origin:
chatPNT M169, sixteen recommended answers accepted at once grew the design to 65 files
(REQUEST R1; ANALYSIS Objective).

## What to review

# Review map -- 55 files against main (merge-base f397dc0b72cf)

| Path | Status | +/- | Class | What to do |
|---|---|---|---|---|
| `CHANGELOG.md` | M | +1/-0 | REVIEW | review |
| `README.md` | M | +1/-1 | REVIEW | review |
| `distributions/course-creator/CHANGELOG.md` | M | +1/-0 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/elicitation.md` | M | +19/-14 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/review.md` | M | +3/-2 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/scripts/shared_manifest.json` | M | +3/-3 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/scripts/test_skill_invariants.py` | M | +55/-0 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/vision.md` | M | +6/-2 | REVIEW | review |
| `distributions/kb-agentic-skill/CHANGELOG.md` | M | +1/-0 | REVIEW | review |
| `distributions/kb-agentic-skill/README.md` | M | +1/-1 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/SKILL.md` | M | +1/-1 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/elicitation.md` | M | +19/-14 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/review.md` | M | +3/-2 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/scripts/shared_manifest.json` | M | +3/-3 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/scripts/test_skill_invariants.py` | M | +55/-0 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/vision.md` | M | +6/-2 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/CHANGELOG.md` | M | +1/-0 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/SKILL.md` | M | +1/-1 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/elicitation.md` | M | +18/-6 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/review.md` | M | +3/-2 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/scripts/shared_manifest.json` | M | +3/-3 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/scripts/test_skill_invariants.py` | M | +55/-0 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/vision.md` | M | +6/-2 | REVIEW | review |
| `skills/agentic-sdlc-skill/SKILL.md` | M | +1/-1 | REVIEW | review |
| `skills/agentic-sdlc-skill/elicitation.md` | M | +19/-15 | REVIEW | review |
| `skills/agentic-sdlc-skill/review.md` | M | +3/-2 | REVIEW | review |
| `skills/agentic-sdlc-skill/scripts/shared_manifest.json` | M | +3/-3 | REVIEW | review |
| `skills/agentic-sdlc-skill/scripts/test_skill_invariants.py` | M | +55/-0 | REVIEW | review |
| `skills/agentic-sdlc-skill/vision.md` | M | +6/-2 | REVIEW | review |
| `ai_docs/audit/audit_plan.md` | M | +3/-3 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/audit/handoff.md` | M | +1/-1 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/solutions/ANALYSIS_question_admission.md` | A | +191/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/solutions/E2E_TEST_question_admission.md` | A | +66/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/solutions/MERGE_REVIEW_question_admission.md` | A | +60/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/strategic/skill_family_agent_workflows.md` | M | +5/-2 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/vision/rulings.md` | M | +1/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/audit/requests/REQUEST_question_admission.md` | A | +38/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/audit/reviews/REVIEW_LOG.md` | M | +2/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_question_admission/CRITERIA.md` | A | +69/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_question_admission/RESULTS.md` | A | +78/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_question_admission/build_replay.py` | A | +134/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_question_admission/candidate.diff` | A | +805/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_question_admission/prompt_new.md` | A | +686/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_question_admission/prompt_new_v1.md` | A | +680/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_question_admission/prompt_new_v2.md` | A | +681/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_question_admission/prompt_new_v3.md` | A | +684/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_question_admission/prompt_old.md` | A | +678/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_question_admission/prompt_old_v1.md` | A | +677/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_question_admission/raw_answers_new_v1.md` | A | +22/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_question_admission/raw_answers_new_v2.md` | A | +27/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_question_admission/raw_answers_old.md` | A | +31/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_question_admission/raw_answers_v3.md` | A | +48/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_question_admission/raw_answers_v4.md` | A | +27/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/memory/INDEX.md` | M | +5/-2 | GENERATED | skip; rewritten by `index` (a CLEAN `check` proves it) or, for SHADOW_ mirrors, exported from devPNT |
| `ai_docs/strategic/features_history.md` | M | +1/-0 | GENERATED | skip; rewritten by `index` (a CLEAN `check` proves it) or, for SHADOW_ mirrors, exported from devPNT |

Totals: REVIEW 29 files (+352/-82); DESIGN 7 files (+327/-6); EVIDENCE 17 files (+5367/-0); GENERATED 2 files (+6/-2)

The judged change: §Ask before the write and §The legality test (new test 3) in the four
`elicitation.md`, and their removed `## Anti-patterns` (code, kb, course; two bullets in
marketing); the Rule Zero one-liner in the code, kb and marketing `SKILL.md`; two sentences of
`vision.md` §8 and one item of the `review.md` design presentation (shared, byte-identical
copies; manifests generated); test class `F108_QuestionAdmission`; row r67 in
`ai_docs/vision/rulings.md`; the READMEs and `skill_family_agent_workflows.md` summaries; the
CHANGELOG lines.

## Already verified

- Replay: v3 old text red on C4 and C5 (2/2), new green; v4 on the final text green on C1-C5
  (2/2), both readers asking only Q7 and Q14 (`harness_question_admission/RESULTS.md`).
- Design review FAIL -> PASS -> PASS (Fable, same reviewer resumed); owner approved the
  design and its cost, "about 1 KB, about 250 tokens" (R2).
- Closure review PASS, 7 WARN + 1 CANNOT VERIFY, each fixed; scoped re-review PASS, 1 WARN
  fixed (REVIEW_LOG).
- Four batteries green after the fixes: 819 / 1172 / 835 / 825; shared copies match the
  manifests; `sdlc_check.py check` CLEAN.

## Your judgement

- **Changed after your approval (R2):** test 3 now says that scope beyond the Vision the agent
  proposes is held even when worded as an approval (closure W4), and the §8 bulk pointer is
  scoped "At L3" (W7). Together about +105 bytes per lens: the code lens is +1,180 bytes,
  about 295 tokens, against the approved "about 1 KB, about 250"; the always-loaded part is
  unchanged (75 bytes). Both were reviewed and replayed (v4), not approved by you.
- The v3 criteria were written after design-review round 1 (post-hoc, declared; both sets
  kept in `CRITERIA.md`).
- Replay answers are excerpts; readers were Sonnet (light tier), two per text.
- The marketing and course templates have no admission test, so their lenses use the fallback
  (rules, Benefit, Success Signals).

## Merge notes

- Branch `feat/question-admission`, worktree `.claude/worktrees/funny-chebyshev-e43e31`.
- CHANGELOG lines sit under Unreleased; the version bump belongs to the release
  (`GUIDE_release.md`).
