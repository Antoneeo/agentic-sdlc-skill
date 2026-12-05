---
feature: F-110
analysis: ANALYSIS_capability_wide_view.md
base: main
---
# Merge review: the capability verdict with the wide view (increment 2)

## Purpose
Give the agent the map it needs at the moment of a reuse verdict, and the coordinator the state
of the work: capability ids in the Component Map, guides that declare which capabilities and
code they cover, one lookup per capability, a note before editing a covered file whose guide
was not read, and `status` across worktrees and branches (ANALYSIS §Increment 2; R4-R7,
R19-R21; Vision Core Problem, Goal "keep understanding durable"). Increment 1 is on main.

## What to review
# Review map -- 47 files against main (merge-base 7dfac9943ab4)

| Path | Status | +/- | Class | What to do |
|---|---|---|---|---|
| `CHANGELOG.md` | M | +2/-0 | REVIEW | review |
| `distributions/course-creator/CHANGELOG.md` | M | +2/-0 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/guides.md` | M | +13/-2 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/scripts/sdlc_core.py` | M | +660/-53 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/scripts/shared_files.py` | M | +1/-0 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/scripts/shared_manifest.json` | M | +5/-4 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/scripts/test_capability.py` | A | +637/-0 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/scripts/test_skill_invariants.py` | M | +20/-1 | REVIEW | review |
| `distributions/kb-agentic-skill/CHANGELOG.md` | M | +2/-0 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/guides.md` | M | +13/-2 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/scripts/sdlc_core.py` | M | +660/-53 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/scripts/shared_files.py` | M | +1/-0 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/scripts/shared_manifest.json` | M | +5/-4 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/scripts/test_capability.py` | A | +637/-0 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/scripts/test_skill_invariants.py` | M | +20/-1 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/templates.md` | M | +9/-4 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/CHANGELOG.md` | M | +2/-0 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/guides.md` | M | +13/-2 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/scripts/sdlc_core.py` | M | +660/-53 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/scripts/shared_files.py` | M | +1/-0 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/scripts/shared_manifest.json` | M | +5/-4 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/scripts/test_capability.py` | A | +637/-0 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/scripts/test_skill_invariants.py` | M | +20/-1 | REVIEW | review |
| `skills/agentic-sdlc-skill/ENFORCEMENT.md` | M | +10/-0 | REVIEW | review |
| `skills/agentic-sdlc-skill/architect.md` | M | +7/-3 | REVIEW | review |
| `skills/agentic-sdlc-skill/coordination.md` | M | +4/-4 | REVIEW | review |
| `skills/agentic-sdlc-skill/guides.md` | M | +13/-2 | REVIEW | review |
| `skills/agentic-sdlc-skill/method.md` | M | +15/-10 | REVIEW | review |
| `skills/agentic-sdlc-skill/scripts/sdlc_core.py` | M | +660/-53 | REVIEW | review |
| `skills/agentic-sdlc-skill/scripts/shared_files.py` | M | +1/-0 | REVIEW | review |
| `skills/agentic-sdlc-skill/scripts/shared_manifest.json` | M | +5/-4 | REVIEW | review |
| `skills/agentic-sdlc-skill/scripts/test_capability.py` | A | +637/-0 | REVIEW | review |
| `skills/agentic-sdlc-skill/scripts/test_skill_invariants.py` | M | +20/-1 | REVIEW | review |
| `skills/agentic-sdlc-skill/templates.md` | M | +9/-4 | REVIEW | review |
| `ai_docs/audit/audit_plan.md` | M | +3/-3 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/audit/project_notes.md` | M | +2/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/reference/GUIDE_hooks.md` | M | +2/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/reference/GUIDE_shared_project_memory.md` | M | +2/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/solutions/ANALYSIS_capability_wide_view.md` | M | +325/-44 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/solutions/E2E_TEST_capability_wide_view.md` | M | +43/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/strategic/architecture.md` | M | +27/-27 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/audit/HANDOFF_capability_wide_view.md` | M | +3/-3 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/audit/requests/REQUEST_capability_wide_view.md` | M | +11/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/audit/reviews/REVIEW_LOG.md` | M | +4/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/audit/handoff.md` | M | +3/-1 | GENERATED | skip; rewritten by `index` (a CLEAN `check` proves it) or, for SHADOW_ mirrors, exported from devPNT |
| `ai_docs/memory/INDEX.md` | M | +5/-5 | GENERATED | skip; rewritten by `index` (a CLEAN `check` proves it) or, for SHADOW_ mirrors, exported from devPNT |
| `ai_docs/reference/INDEX.md` | M | +6/-6 | GENERATED | skip; rewritten by `index` (a CLEAN `check` proves it) or, for SHADOW_ mirrors, exported from devPNT |

Totals: REVIEW 34 files (+5406/-265); DESIGN 7 files (+404/-74); EVIDENCE 3 files (+18/-3); GENERATED 3 files (+14/-12)

The four copies of `sdlc_core.py` and `test_capability.py` are byte-identical
(`shared_files.py`): read one of each.

## Already verified
- Design review: round 1 FAIL (3 BLOCK, 9 WARN), round 2 PASS with 4 WARN, scoped re-check
  PASS (REVIEW_LOG, Fable, 2026-12-05).
- Owner design approval, cost, FS10 in, FS11 in the edit hook: REQUEST R37.
- Closure review: round 1 FAIL (1 BLOCK: the note missed uppercase `covers:` paths on Windows),
  round 2 PASS; N1 (glob negation) fixed after it with a parity test (REVIEW_LOG, Opus).
- Suites after the closure fixes: code 907, KB 1460, marketing 923, course 913 passed, 0 failed;
  then the glob-negation fix with `test_capability`, `test_constraints`, `test_verdict` and
  `test_drift` green in all four trees; 38 shared files identical; `check` CLEAN after re-mark.
- Live on this repository: `capability hook-wiring` prints the row and `GUIDE_hooks.md`;
  `status` reads 15 locations in about 8 s, BLOCKED first, no count.

## Your judgement
- Cost accepted in R37; added at every session only the ids of tagged guides in orientation
  (here two guides). The note runs in the existing recall hook: it reads the guides'
  frontmatter on every edit of a project with guides.
- Departures from the design, declared in the Diary: the note never trims the constraints
  (their 15 lines bound the rows only); no entry-point help change; `ENFORCEMENT.md` in the code
  lens only; worktree paths read without `confine_under` (they come from git, not a document).
- Mixed versions: once a guide is tagged and the router regenerated, a teammate on an older
  skill gets "router not aligned" until upgrading (in the CHANGELOG).
- The two document guides of this repository are left untagged: a document guide changes
  only with your confirmation. Tag them if you want them selected by capability.
- One test skips without symlink privilege (Windows): the link confinement is exercised only
  where symlinks can be created.
- Owed: merge into main; E2E S6-S9 and R3 (`solutions/E2E_TEST_capability_wide_view.md`); release.

## Merge notes
Generated files (`INDEX.md`, `reference/INDEX.md`, `memory/INDEX.md`, `audit/handoff.md`):
regenerate with `index`, never resolve by hand. After a squash or rebase merge, re-mark on main.
