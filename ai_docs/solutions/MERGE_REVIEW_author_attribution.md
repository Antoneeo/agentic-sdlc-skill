---
feature: F-103
analysis: ANALYSIS_author_attribution.md
base: main
---
# Merge review: the skills credit their author

## Purpose

The owner asked to be recognized as the author and mentioned by the agent (REQUEST R1). The
four skills now state who made them: one statement in a shared `ABOUT.md`, printed at the end
of each install step, shown under each README title, and given by the agent in the user's
language when asked who made the skill — never unasked (R2). Design approved by the owner (R3).

## What only a human can judge

1. **The download figure.** The statement says "downloaded over 50,000 times on npm (as of
   November 2026)". On 2026-11-20 the public npm API summed 47,685 for the four packages; you
   reported 49,890. Check the npm total is at least 50,000 before you publish; if a release
   slips past November, the dated claim stays true but you may want to refresh it.
2. The wording "as a free-time project" renders "nel suo tempo libero" without a pronoun; check
   it reads as you want in English.
3. Mentioning on request only means a user who never asks sees the statement once, at install.

## What was verified, by which gate

- New tests: `AuthorAttribution` (3 tests, shared battery ×4: the statement's facts, the
  `**Author.**` line, README equal to `ABOUT.md`, `ABOUT.md` in `files`) and an F-103 test in
  each `test_clients.js` (helper returns `''` for a missing file; install output carries the
  statement). All red before the implementation.
- Batteries: Python code 700, kb 1032, mkt 716, course 706; `node scripts/test_clients.js`
  77/53/53/5; the four `ABOUT.md` and manifests identical.
- Probe `harness_author_attribution/probe_install.js`: 4/4 MISSING on main, 4/4 SHOWN here.
  Replay (`REPLAY.md`): asked in Italian, the agent gives the statement with its date; on an
  ordinary task it says nothing about it. Before: no free-time origin, no figure.
- Design review PASS (8 WARN fixed), closure review PASS (3 WARN fixed), each with a scoped
  re-review PASS. Rows in REVIEW_LOG.

## Not done

No version bump, tag, push or publish: release follows GUIDE_release.md when you merge. The E2E
script (`E2E_TEST_author_attribution.md`) runs after install. Session orientation is unchanged
by design.

## What to review

| Path | Status | +/- | Class | What to do |
|---|---|---|---|---|
| `CHANGELOG.md` | M | +4/-0 | REVIEW | review |
| `README.md` | M | +4/-0 | REVIEW | review |
| `distributions/course-creator/CHANGELOG.md` | M | +4/-0 | REVIEW | review |
| `distributions/course-creator/README.md` | M | +4/-0 | REVIEW | review |
| `distributions/course-creator/package.json` | M | +1/-0 | REVIEW | review |
| `distributions/course-creator/scripts/lib.js` | M | +12/-0 | REVIEW | review |
| `distributions/course-creator/scripts/postinstall.js` | M | +3/-1 | REVIEW | review |
| `distributions/course-creator/scripts/test_clients.js` | M | +17/-0 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/ABOUT.md` | A | +12/-0 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/SKILL.md` | M | +2/-0 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/scripts/sdlc_check.py` | M | +1/-1 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/scripts/shared_files.py` | M | +3/-0 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/scripts/shared_manifest.json` | M | +3/-2 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/scripts/test_skill_invariants.py` | M | +42/-0 | REVIEW | review |
| `distributions/kb-agentic-skill/CHANGELOG.md` | M | +4/-0 | REVIEW | review |
| `distributions/kb-agentic-skill/README.md` | M | +4/-0 | REVIEW | review |
| `distributions/kb-agentic-skill/package.json` | M | +1/-0 | REVIEW | review |
| `distributions/kb-agentic-skill/scripts/lib.js` | M | +12/-0 | REVIEW | review |
| `distributions/kb-agentic-skill/scripts/postinstall.js` | M | +3/-1 | REVIEW | review |
| `distributions/kb-agentic-skill/scripts/test_clients.js` | M | +18/-0 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/ABOUT.md` | A | +12/-0 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/SKILL.md` | M | +2/-0 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/scripts/sdlc_check.py` | M | +1/-1 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/scripts/shared_files.py` | M | +3/-0 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/scripts/shared_manifest.json` | M | +3/-2 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/scripts/test_skill_invariants.py` | M | +42/-0 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/CHANGELOG.md` | M | +4/-0 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/README.md` | M | +4/-0 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/package.json` | M | +1/-0 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/scripts/lib.js` | M | +12/-0 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/scripts/postinstall.js` | M | +3/-1 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/scripts/test_clients.js` | M | +18/-0 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/ABOUT.md` | A | +12/-0 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/SKILL.md` | M | +2/-0 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/scripts/mkt_check.py` | M | +1/-1 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/scripts/shared_files.py` | M | +3/-0 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/scripts/shared_manifest.json` | M | +3/-2 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/scripts/test_skill_invariants.py` | M | +42/-0 | REVIEW | review |
| `package.json` | M | +1/-0 | REVIEW | review |
| `scripts/lib.js` | M | +12/-0 | REVIEW | review |
| `scripts/postinstall.js` | M | +3/-1 | REVIEW | review |
| `scripts/test_clients.js` | M | +18/-0 | REVIEW | review |
| `skills/agentic-sdlc-skill/ABOUT.md` | A | +12/-0 | REVIEW | review |
| `skills/agentic-sdlc-skill/SKILL.md` | M | +2/-0 | REVIEW | review |
| `skills/agentic-sdlc-skill/scripts/sdlc_check.py` | M | +1/-1 | REVIEW | review |
| `skills/agentic-sdlc-skill/scripts/shared_files.py` | M | +3/-0 | REVIEW | review |
| `skills/agentic-sdlc-skill/scripts/shared_manifest.json` | M | +3/-2 | REVIEW | review |
| `skills/agentic-sdlc-skill/scripts/test_skill_invariants.py` | M | +42/-0 | REVIEW | review |
| `ai_docs/solutions/ANALYSIS_author_attribution.md` | A | +180/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/solutions/E2E_TEST_author_attribution.md` | A | +60/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/strategic/existing_features.md` | M | +2/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/audit/requests/REQUEST_author_attribution.md` | A | +42/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/audit/reviews/REVIEW_LOG.md` | M | +2/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_author_attribution/REPLAY.md` | A | +25/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_author_attribution/probe_install.js` | A | +34/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/memory/INDEX.md` | M | +3/-1 | GENERATED | skip; rewritten by `index` (a CLEAN `check` proves it) or, for SHADOW_ mirrors, exported from devPNT |
| `ai_docs/strategic/features_history.md` | M | +1/-0 | GENERATED | skip; rewritten by `index` (a CLEAN `check` proves it) or, for SHADOW_ mirrors, exported from devPNT |

Totals: REVIEW 48 files (+419/-16); DESIGN 3 files (+242/-0); EVIDENCE 4 files (+103/-0); GENERATED 2 files (+4/-1)
