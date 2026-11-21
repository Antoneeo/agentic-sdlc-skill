---
feature: F-105
analysis: ANALYSIS_ceremony_sizing.md
base: main
---
# Merge review: the reviewer is resumed between rounds

## Purpose

A later round of a review (the scoped re-review of the fixes) now goes to the reviewer that
ran the round before, resumed by a further message, instead of a new context that rereads
the whole design and source. A new context only where the reviewer cannot be resumed, works
from a compacted context (it says so opening its verdict), or the round moves tier. First
step of F-105, from the chatPNT M168 token report (REQUEST R1-R4; ANALYSIS Objective).

## What to review

# Review map -- 38 files against 63ebe523 (merge-base 63ebe523b2fa)

| Path | Status | +/- | Class | What to do |
|---|---|---|---|---|
| `CHANGELOG.md` | M | +1/-0 | REVIEW | review |
| `distributions/course-creator/CHANGELOG.md` | M | +1/-0 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/dispatch.md` | M | +2/-1 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/review.md` | M | +13/-1 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/scripts/shared_manifest.json` | M | +3/-3 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/scripts/test_skill_invariants.py` | M | +29/-0 | REVIEW | review |
| `distributions/kb-agentic-skill/CHANGELOG.md` | M | +1/-0 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/dispatch.md` | M | +2/-1 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/review.md` | M | +13/-1 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/scripts/shared_manifest.json` | M | +3/-3 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/scripts/test_skill_invariants.py` | M | +29/-0 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/CHANGELOG.md` | M | +1/-0 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/dispatch.md` | M | +2/-1 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/review.md` | M | +13/-1 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/scripts/shared_manifest.json` | M | +3/-3 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/scripts/test_skill_invariants.py` | M | +29/-0 | REVIEW | review |
| `skills/agentic-sdlc-skill/dispatch.md` | M | +2/-1 | REVIEW | review |
| `skills/agentic-sdlc-skill/review.md` | M | +13/-1 | REVIEW | review |
| `skills/agentic-sdlc-skill/scripts/shared_manifest.json` | M | +3/-3 | REVIEW | review |
| `skills/agentic-sdlc-skill/scripts/test_skill_invariants.py` | M | +29/-0 | REVIEW | review |
| `ai_docs/audit/audit_plan.md` | M | +3/-3 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/solutions/ANALYSIS_ceremony_sizing.md` | A | +151/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/solutions/E2E_TEST_ceremony_sizing.md` | A | +66/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/strategic/skill_family_agent_workflows.md` | M | +4/-2 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/vision/rulings.md` | M | +1/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/audit/requests/REQUEST_ceremony_sizing.md` | A | +40/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/audit/reviews/REVIEW_LOG.md` | M | +2/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_ceremony_sizing/CRITERIA.md` | A | +21/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_ceremony_sizing/REPORT_skill_token_efficiency_M168.md` | A | +58/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_ceremony_sizing/RESULTS.md` | A | +34/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_ceremony_sizing/build_replay.py` | A | +59/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_ceremony_sizing/candidate.diff` | A | +38/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_ceremony_sizing/prompt_new.md` | A | +832/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_ceremony_sizing/prompt_old.md` | A | +821/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_ceremony_sizing/raw_answers_v1.md` | A | +19/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_ceremony_sizing/raw_answers_v2.md` | A | +16/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/memory/INDEX.md` | M | +4/-2 | GENERATED | skip; rewritten by `index` (a CLEAN `check` proves it) or, for SHADOW_ mirrors, exported from devPNT |
| `ai_docs/strategic/features_history.md` | M | +1/-0 | GENERATED | skip; rewritten by `index` (a CLEAN `check` proves it) or, for SHADOW_ mirrors, exported from devPNT |

Totals: REVIEW 20 files (+192/-20); DESIGN 5 files (+225/-5); EVIDENCE 11 files (+1940/-0); GENERATED 2 files (+5/-2)

The judged change is small: `skills/agentic-sdlc-skill/review.md` (one paragraph in
§Review-driven corrections), `dispatch.md` (one sentence), the test class
`F105_ReviewerResumed`, row r64 in `ai_docs/vision/rulings.md`, one sentence in
`ai_docs/strategic/skill_family_agent_workflows.md`, the CHANGELOG line. The distribution
files are byte-identical copies; the manifests are generated.

## Already verified

- Replay: old text red (1 of 2 readers starts a new reviewer), new text green (2 of 2)
  (`harness_ceremony_sizing/RESULTS.md`).
- New test fails on the old text, passes on the new; four batteries OK at HEAD (801, 807,
  1154, 817), re-run by the closure reviewer.
- Shared copies identical to the manifests (sha256); `sdlc_check.py check` CLEAN.
- Design review FAIL -> PASS (3 rounds) and closure review PASS (provisional) -> PASS
  (2 rounds), rounds after the first on the same reviewer resumed (REVIEW_LOG).

## Your judgement

- Whether "independence is from the author, not from its own earlier round" is the reading
  you want for every lens.
- The declared residual: a reviewer unaware of its own compaction cannot report it.
- The replay answers are excerpts, and criteria-before-doctrine rests on the author.

## Merge notes

- Branch `feat/ceremony-sizing`, worktree `.claude/worktrees/f105-ceremony-sizing`.
- CHANGELOG lines sit under Unreleased; the version bump belongs to the release
  (`GUIDE_release.md`).
