---
feature: F-113
analysis: ANALYSIS_skill_update_check.md
base: main
---
# Merge review: Skill update check

## Purpose
A session on an outdated skill now says so: at a real session start the agent recommends
a newer stable release of an installed family skill, asks once, and installs it on the
person's yes (REQUEST R1, R2). It serves the Vision Goal «installable, upgradable and
maintainable by the people who use it» through the v12 closed network exception (R4).

## What to review
# Review map -- 54 files against main (merge-base 4e8e41097e48)

| Path | Status | +/- | Class | What to do |
|---|---|---|---|---|
| `README.md` | M | +3/-2 | REVIEW | review |
| `distributions/course-creator/README.md` | M | +1/-1 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/ENFORCEMENT.md` | M | +24/-0 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/scripts/sdlc_core.py` | M | +322/-1 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/scripts/shared_files.py` | M | +1/-0 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/scripts/shared_manifest.json` | M | +3/-2 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/scripts/test_update_check.py` | A | +395/-0 | REVIEW | review |
| `distributions/kb-agentic-skill/README.md` | M | +5/-4 | REVIEW | review |
| `distributions/kb-agentic-skill/scripts/lib.js` | M | +20/-8 | REVIEW | review |
| `distributions/kb-agentic-skill/scripts/postinstall.js` | M | +12/-1 | REVIEW | review |
| `distributions/kb-agentic-skill/scripts/preuninstall.js` | M | +9/-1 | REVIEW | review |
| `distributions/kb-agentic-skill/scripts/test_clients.js` | M | +53/-1 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/ENFORCEMENT.md` | M | +24/-0 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/scripts/sdlc_core.py` | M | +322/-1 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/scripts/shared_files.py` | M | +1/-0 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/scripts/shared_manifest.json` | M | +3/-2 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/scripts/test_update_check.py` | A | +395/-0 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/README.md` | M | +2/-1 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/scripts/lib.js` | M | +20/-8 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/scripts/postinstall.js` | M | +12/-1 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/scripts/preuninstall.js` | M | +9/-1 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/scripts/test_clients.js` | M | +53/-1 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/ENFORCEMENT.md` | M | +24/-0 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/scripts/sdlc_core.py` | M | +322/-1 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/scripts/shared_files.py` | M | +1/-0 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/scripts/shared_manifest.json` | M | +3/-2 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/scripts/test_update_check.py` | A | +395/-0 | REVIEW | review |
| `scripts/lib.js` | M | +13/-2 | REVIEW | review |
| `scripts/postinstall.js` | M | +15/-1 | REVIEW | review |
| `scripts/test_clients.js` | M | +88/-6 | REVIEW | review |
| `skills/agentic-sdlc-skill/ENFORCEMENT.md` | M | +27/-3 | REVIEW | review |
| `skills/agentic-sdlc-skill/evals/scenarios/update_notice_asks_once.md` | A | +15/-0 | REVIEW | review |
| `skills/agentic-sdlc-skill/scripts/sdlc_core.py` | M | +322/-1 | REVIEW | review |
| `skills/agentic-sdlc-skill/scripts/shared_files.py` | M | +1/-0 | REVIEW | review |
| `skills/agentic-sdlc-skill/scripts/shared_manifest.json` | M | +3/-2 | REVIEW | review |
| `skills/agentic-sdlc-skill/scripts/test_update_check.py` | A | +395/-0 | REVIEW | review |
| `ai_docs/audit/handoff.md` | M | +1/-1 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/reference/.sources/hooks-f73631d5.md` | A | +838/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/reference/GUIDE_hooks.md` | M | +60/-29 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/solutions/ANALYSIS_skill_update_check.md` | A | +317/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/solutions/E2E_TEST_skill_update_check.md` | A | +108/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/solutions/PROPOSAL_vision_v12_update_check.md` | A | +29/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/strategic/architecture.md` | M | +3/-2 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/strategic/skill_family_agent_workflows.md` | M | +10/-1 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/vision/project_vision.md` | M | +29/-3 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/vision/rulings.md` | M | +1/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/audit/requests/REQUEST_skill_update_check.md` | A | +65/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/audit/reviews/BLIND_VISION_REVIEW_2026-07-27.md` | M | +16/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/audit/reviews/REVIEW_LOG.md` | M | +2/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_update_check/probe_baseline.py` | A | +53/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_update_check/probe_e2e.py` | A | +77/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/memory/INDEX.md` | M | +8/-5 | GENERATED | skip; rewritten by `index` (a CLEAN `check` proves it) or, for SHADOW_ mirrors, exported from devPNT |
| `ai_docs/reference/INDEX.md` | M | +1/-1 | GENERATED | skip; rewritten by `index` (a CLEAN `check` proves it) or, for SHADOW_ mirrors, exported from devPNT |
| `ai_docs/strategic/features_history.md` | M | +1/-0 | GENERATED | skip; rewritten by `index` (a CLEAN `check` proves it) or, for SHADOW_ mirrors, exported from devPNT |

Totals: REVIEW 36 files (+3313/-54); DESIGN 10 files (+1396/-36); EVIDENCE 5 files (+213/-0); GENERATED 3 files (+10/-6)

The map was run on the branch with the untracked owner file `NOVITA_2026-12-06.md` present in
the working tree; it is not part of this change and its row is removed above.

## Already verified
- Vision v12 amendment: three blind rounds, PASS at round 3 (`BLIND_VISION_REVIEW_2026-07-27.md`
  Round 15); owner approval of the final text and cost: REQUEST R4; ruling `rulings.md` r82.
- Design review (deep, Fable, 2 rounds): FAIL → PASS; REVIEW_LOG 2026-12-18 row
  "F-113 ANALYSIS_skill_update_check.md". Owner design approval and residuals R-a..R-e: REQUEST R5.
- Closure review (deep, Opus, 2 rounds, same reviewer resumed): FAIL → PASS; REVIEW_LOG
  2026-12-19 row "F-113 closure". It covered the code, tests, harness, ENFORCEMENT ×4, READMEs,
  `architecture.md`, `GUIDE_hooks.md` and its snapshot, the E2E script.
- Batteries on 8689322a: `python -m unittest discover -s . -p "test_*.py"` code 951, kb 1504,
  mkt 967, course 957 OK; `node test_clients.js` 82 / 54 / 54 / 5 pass, 0 fail.
- Probes: `harness_update_check/probe_baseline.py` A–D and `probe_e2e.py` E1–E6 PASS against the
  real registry, FAIL under `--negate`.
- `sdlc_check.py check --root .`: CLEAN after `mark` (closure commit).
- `skill_family_agent_workflows.md`: one item added, one count corrected (28 → 39 shared
  files); covered by no review.

## Your judgement
- Deviation from the approved design, stated in the ANALYSIS: the notice compares the
  registry's highest release with the installed version re-read at session start.
- Accepted residuals (R5): R-a compromised publisher or mirror (control: the person's yes);
  R-b a headless real start consumes the notice (a failed print does too, W5); R-c no check
  for course-only installs or clients without SessionStart, Codex only if it sends a
  `startup` source; R-d the first lens's entry serves all; R-e up to a day plus one session
  after publication. Course has no stable release, so it is never proposed today.
- CANNOT VERIFY before merge: AC9 (installed version after a yes), real Claude Code start and
  resume, Codex `source`, the eval scenario's agent behaviour, npm not counting metadata reads.
- Decisions still owed: release and version numbers (all four packages change).

## Merge notes
- Generated files (`INDEX.md`, `reference/INDEX.md`, `memory/INDEX.md`, `features_history.md`,
  `audit/handoff.md`): on conflict regenerate with `sdlc_check.py index`, never by hand.
- After a squash or rebase merge, re-run `mark` on the integration branch (`audit_plan.md`).
- Existing installs ≤ 1.61.0 get the hook only from their next install of a later release.
- Tester script: `E2E_TEST_skill_update_check.md` (S1–S7, R1–R4).
