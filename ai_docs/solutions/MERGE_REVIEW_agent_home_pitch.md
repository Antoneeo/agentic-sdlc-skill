---
feature: F-104
analysis: ANALYSIS_agent_home_pitch.md
base: main
---
# Merge review: what I can become

## Purpose

In a folder or repository with no `ai_docs/` near it, the agent copies the author's speech
(`WHAT_I_CAN_BECOME.md`, Italian and English) word for word in the person's language. It
then asks once whether to make the folder an agent home, or to adopt the skills for the
repository. A "no" is never asked again, and in a repository it is kept inside `.git/`.
The same speech answers "what do the skills do?" (ANALYSIS Objective; owner R1-R12).

## What to review

# Review map -- 76 files against main (merge-base 166730e9d9af)

| Path | Status | +/- | Class | What to do |
|---|---|---|---|---|
| `CHANGELOG.md` | M | +1/-0 | REVIEW | review |
| `README.md` | M | +1/-1 | REVIEW | review |
| `distributions/course-creator/CHANGELOG.md` | M | +1/-0 | REVIEW | review |
| `distributions/course-creator/package.json` | M | +1/-0 | REVIEW | review |
| `distributions/course-creator/scripts/lib.js` | M | +3/-1 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/ABOUT.md` | M | +6/-3 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/SKILL.md` | M | +1/-1 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/WHAT_I_CAN_BECOME.md` | A | +84/-0 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/memory.md` | M | +8/-0 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/scripts/sdlc_check.py` | M | +1/-1 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/scripts/sdlc_core.py` | M | +337/-18 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/scripts/shared_files.py` | M | +3/-0 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/scripts/shared_manifest.json` | M | +7/-6 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/scripts/test_agent_home.py` | M | +583/-3 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/scripts/test_session_start.py` | M | +19/-7 | REVIEW | review |
| `distributions/kb-agentic-skill/CHANGELOG.md` | M | +1/-0 | REVIEW | review |
| `distributions/kb-agentic-skill/README.md` | M | +1/-1 | REVIEW | review |
| `distributions/kb-agentic-skill/package.json` | M | +1/-0 | REVIEW | review |
| `distributions/kb-agentic-skill/scripts/lib.js` | M | +3/-1 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/ABOUT.md` | M | +6/-3 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/SKILL.md` | M | +1/-1 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/WHAT_I_CAN_BECOME.md` | A | +84/-0 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/evals/scenarios/hook_orients_session.md` | M | +2/-2 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/memory.md` | M | +8/-0 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/scripts/sdlc_check.py` | M | +1/-1 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/scripts/sdlc_core.py` | M | +337/-18 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/scripts/shared_files.py` | M | +3/-0 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/scripts/shared_manifest.json` | M | +7/-6 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/scripts/test_agent_home.py` | M | +583/-3 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/scripts/test_session_start.py` | M | +19/-7 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/CHANGELOG.md` | M | +1/-0 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/README.md` | M | +1/-1 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/package.json` | M | +1/-0 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/scripts/lib.js` | M | +3/-1 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/ABOUT.md` | M | +6/-3 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/SKILL.md` | M | +1/-1 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/WHAT_I_CAN_BECOME.md` | A | +84/-0 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/memory.md` | M | +8/-0 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/scripts/mkt_check.py` | M | +1/-1 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/scripts/sdlc_core.py` | M | +337/-18 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/scripts/shared_files.py` | M | +3/-0 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/scripts/shared_manifest.json` | M | +7/-6 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/scripts/test_agent_home.py` | M | +583/-3 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/scripts/test_session_start.py` | M | +19/-7 | REVIEW | review |
| `package.json` | M | +1/-0 | REVIEW | review |
| `scripts/lib.js` | M | +3/-1 | REVIEW | review |
| `skills/agentic-sdlc-skill/ABOUT.md` | M | +6/-3 | REVIEW | review |
| `skills/agentic-sdlc-skill/SKILL.md` | M | +1/-1 | REVIEW | review |
| `skills/agentic-sdlc-skill/WHAT_I_CAN_BECOME.md` | A | +84/-0 | REVIEW | review |
| `skills/agentic-sdlc-skill/evals/scenarios/hook_orients_session.md` | M | +2/-2 | REVIEW | review |
| `skills/agentic-sdlc-skill/memory.md` | M | +8/-0 | REVIEW | review |
| `skills/agentic-sdlc-skill/scripts/sdlc_check.py` | M | +1/-1 | REVIEW | review |
| `skills/agentic-sdlc-skill/scripts/sdlc_core.py` | M | +337/-18 | REVIEW | review |
| `skills/agentic-sdlc-skill/scripts/shared_files.py` | M | +3/-0 | REVIEW | review |
| `skills/agentic-sdlc-skill/scripts/shared_manifest.json` | M | +7/-6 | REVIEW | review |
| `skills/agentic-sdlc-skill/scripts/test_agent_home.py` | M | +583/-3 | REVIEW | review |
| `skills/agentic-sdlc-skill/scripts/test_session_start.py` | M | +19/-7 | REVIEW | review |
| `ai_docs/solutions/ANALYSIS_agent_home_pitch.md` | A | +314/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/solutions/E2E_TEST_agent_home_pitch.md` | A | +84/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/solutions/MERGE_REVIEW_agent_home_pitch.md` | A | +151/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/strategic/architecture.md` | M | +1/-1 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/vision/rulings.md` | M | +1/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/audit/requests/REQUEST_agent_home_pitch.md` | A | +106/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/audit/reviews/REVIEW_LOG.md` | M | +2/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_agent_home_pitch/probe.sh` | A | +20/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_agent_home_pitch/probe_after.txt` | A | +9/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_agent_home_pitch/probe_baseline_asis.txt` | A | +9/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_agent_home_pitch/shapes/empty/.keep` | A | +0/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_agent_home_pitch/shapes/group/sub/proj/ai_docs/README.md` | A | +1/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_agent_home_pitch/shapes/home/ai_docs/README.md` | A | +4/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_agent_home_pitch/shapes/home/kb/doc.md` | A | +1/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_agent_home_pitch/shapes/notes/note.md` | A | +1/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_agent_home_pitch/shapes/repo/src/a.py` | A | +1/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_agent_home_pitch/shapes/withproj/p1/ai_docs/README.md` | A | +1/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/memory/INDEX.md` | M | +5/-2 | GENERATED | skip; rewritten by `index` (a CLEAN `check` proves it) or, for SHADOW_ mirrors, exported from devPNT |
| `ai_docs/strategic/features_history.md` | M | +1/-0 | GENERATED | skip; rewritten by `index` (a CLEAN `check` proves it) or, for SHADOW_ mirrors, exported from devPNT |

Totals: REVIEW 57 files (+4223/-167); DESIGN 5 files (+551/-1); EVIDENCE 12 files (+155/-0); GENERATED 2 files (+6/-2)

## Already verified

- Design review: rounds 1-3, FAIL, then PASS (provisional), then PASS. Deep review on
  Fable; REVIEW_LOG row of 2026-11-21. Covered the ANALYSIS, the request record and the
  harness.
- Owner decisions:
  - R5: a "no" in a repository lives in `.git/`;
  - R6: F-103 merged first;
  - R7: the speech lives in a file, in Italian and English;
  - R8: "volte", and the `ABOUT.md` exception;
  - R9: a "no" is kept per folder outside git;
  - R10: final wording approved;
  - R12: the speech also answers "what do the skills do?".
- Design approval: R11. It was given after the code had been written, because the agent
  skipped the approval step. The closure review caught this (B1); the design was
  presented late and approved.
- Closure code review: FAIL (B1 approval, 7 WARN), then PASS on the scoped re-review (1
  WARN, test W8, fixed in `9ed8022b`). Deep review on Opus; REVIEW_LOG row of 2026-11-21.
  Covered `main...3aea85c3`. R12 (`e91e0d02`: SKILL.md line x4, ABOUT.md, speech
  header, one test) came after it and has its own light review on Sonnet: PASS, with one
  cosmetic nit (a long line in ABOUT.md).
- Batteries and checks at the closure commit:
  - code, kb, mkt, course batteries green;
  - `node scripts/test_clients.js` 77/77;
  - `shared_files.py`: 37 files identical;
  - probe as in `probe_after.txt`;
  - `check` CLEAN.

## Your judgement

- Deviations from the design, accepted by the closure review:
  - `offer_declined` takes the subject tuple;
  - an oversize marker is overwritten on write;
  - a scan cap counting every entry (20,000) was added beside the 2,000-folder cap (W5).
- Accepted residuals:
  - a Documents folder with more than 2,000 folders, or 20,000 entries, never gets the
    offer;
  - the home directory never gets it;
  - the speech appears once in every unmanaged folder a person opens, until they answer
    (R1).
- CANNOT VERIFY:
  - the npm total of 50,000 or more (49,890 recorded on 2026-11-20): check before
    release;
  - `@antoneeo/distill-skill` is not in this repository;
  - worktrees and submodules were tested with hand-built `.git` files, not real ones.
- Decisions still owed, yours: merge into main, release and version.

## Merge notes

`main` is at `166730e9` (F-101 and F-103 merged); this branch is built on it. Merge with
`--no-ff` or fast-forward. If anything lands on main first, regenerate the generated files
with `sdlc_check.py index` and never resolve them by hand. Re-run `mark` after a squash
merge. Hand `E2E_TEST_agent_home_pitch.md` to whoever tests after install.
