---
feature: F-114
analysis: ANALYSIS_docs_site_coverage.md
base: main
---
# Merge review: Docs site coverage

## Purpose
The docs site again shows what the agent reads — the known-defects register, leases, audit
plan, KB inventory, request records and review reports — and a battery test keeps it so as
the skills change (REQUEST R1, R2, R3; tree per R4). It serves the Vision Goal «keep
understanding durable across sessions» through r29 (ANALYSIS §Feature Vision).

## What to review
# Review map -- 28 files against main (merge-base ac1ae8f63fb8)

| Path | Status | +/- | Class | What to do |
|---|---|---|---|---|
| `distributions/course-creator/skills/course-creator/docs_site/strings.js` | M | +3/-0 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/scripts/docs_site.py` | M | +140/-23 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/scripts/shared_manifest.json` | M | +3/-3 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/scripts/test_docs_site.py` | M | +171/-4 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/docs_site/strings.js` | M | +3/-0 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/scripts/docs_site.py` | M | +140/-23 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/scripts/shared_manifest.json` | M | +3/-3 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/scripts/test_docs_site.py` | M | +171/-4 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/docs_site/strings.js` | M | +3/-0 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/scripts/docs_site.py` | M | +140/-23 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/scripts/shared_manifest.json` | M | +3/-3 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/scripts/test_docs_site.py` | M | +171/-4 | REVIEW | review |
| `skills/agentic-sdlc-skill/docs_site/strings.js` | M | +3/-0 | REVIEW | review |
| `skills/agentic-sdlc-skill/scripts/docs_site.py` | M | +140/-23 | REVIEW | review |
| `skills/agentic-sdlc-skill/scripts/shared_manifest.json` | M | +3/-3 | REVIEW | review |
| `skills/agentic-sdlc-skill/scripts/test_docs_site.py` | M | +171/-4 | REVIEW | review |
| `ai_docs/audit/audit_plan.md` | M | +4/-4 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/reference/.sources/docs-site-coverage.md` | A | +73/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/reference/GUIDE_docs_site_coverage.md` | A | +56/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/solutions/ANALYSIS_docs_site_coverage.md` | A | +288/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/solutions/E2E_TEST_docs_site_coverage.md` | A | +75/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/strategic/architecture.md` | M | +1/-1 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/audit/requests/REQUEST_docs_site_coverage.md` | A | +38/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/audit/reviews/REVIEW_LOG.md` | M | +4/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/INDEX.md` | M | +1/-0 | GENERATED | skip; rewritten by `index` (a CLEAN `check` proves it) or, for SHADOW_ mirrors, exported from devPNT |
| `ai_docs/memory/INDEX.md` | M | +4/-1 | GENERATED | skip; rewritten by `index` (a CLEAN `check` proves it) or, for SHADOW_ mirrors, exported from devPNT |
| `ai_docs/reference/INDEX.md` | M | +1/-0 | GENERATED | skip; rewritten by `index` (a CLEAN `check` proves it) or, for SHADOW_ mirrors, exported from devPNT |
| `ai_docs/strategic/features_history.md` | M | +1/-0 | GENERATED | skip; rewritten by `index` (a CLEAN `check` proves it) or, for SHADOW_ mirrors, exported from devPNT |

Totals: REVIEW 16 files (+1268/-120); DESIGN 6 files (+497/-5); EVIDENCE 2 files (+42/-0); GENERATED 4 files (+7/-1)

The four copies of each shared file are identical (`shared_files.py`); review one set,
under `skills/agentic-sdlc-skill/`.

## Already verified
- Design review: REVIEW_LOG rows 2026-12-19 F-114 ANALYSIS (deep, Fable): round 1 FAIL,
  round 2 PASS with WARN, round 3 scoped re-review PASS; covered the ANALYSIS, the request
  record and the probe tests. Design approved under delegation: REQUEST R5.
- Closure review: REVIEW_LOG row 2026-12-19 F-114 closure (deep, Opus): PASS → PASS in two
  rounds; covered the code, the tests, the four copies, the guide and its snapshot, the
  Component Map row and the E2E script.
- Owner decisions: R4 «Sì, opzione A» (audit documents in the tree, reversing F-072 R23 for
  the tree only).
- Tests at 5a644904: full battery green — code 965 (6 skipped), course 971, kb 1518, mkt 981;
  the new tests red on `ac1ae8f6` in every lens (closure review round 2).
- `shared_files.py`: 39 shared files identical. `sdlc_check.py check`: CLEAN after `mark`.

## Your judgement
- Deviations from the approved design: none; the closure corrections added the docs-root
  guard to the work page and the chronology (T2), beyond the audit pages the design named.
- Accepted residuals: the `--zip` archive carries the register and the leases, as the
  repository does (T3); the coverage test cannot see a path written as a bare file name
  (FS5, stated in the guide).
- CANNOT VERIFY: the real symlink/junction probe is skipped on this machine; confinement
  rests on the patched-guard probe and `_memory_safe`'s own tests.
- Decisions still owed: merge into main; whether a release carries it.

## Merge notes
Generated files (`INDEX.md`, `reference/INDEX.md`, `memory/INDEX.md`,
`strategic/features_history.md`, `audit/handoff.md`) may conflict: regenerate with
`sdlc_check.py index`, never resolve by hand. After a squash or rebase merge, re-run
`mark` on main. E2E script for the tester: `solutions/E2E_TEST_docs_site_coverage.md`.
