---
feature: F-117
analysis: ANALYSIS_verdict_per_prompt.md
base: main
---
# Merge review: a router verdict counts only after the user's latest message

## Purpose

On Claude Code the verdict hook now accepts a guide-router verdict only when the agent
wrote it after the user's latest message, so a new request in a long session can no
longer be edited on a verdict written for earlier work (ANALYSIS §Feature Vision:
anti-myopia). Codex keeps session scope (D2). Port of the unmerged branch
`claude/verdict-per-prompt` (F-096, 1.55.0) onto 1.62.0.

## What to review

`sdlc_check.py review-map --root . --base main`:

| Path | Status | +/- | Class | What to do |
|---|---|---|---|---|
| `distributions/course-creator/skills/course-creator/ENFORCEMENT.md` | M | +2/-2 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/SKILL.md` | M | +1/-1 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/scripts/sdlc_core.py` | M | +64/-5 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/scripts/shared_manifest.json` | M | +2/-2 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/scripts/test_verdict.py` | M | +152/-0 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/ENFORCEMENT.md` | M | +2/-2 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/SKILL.md` | M | +1/-1 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/scripts/sdlc_core.py` | M | +64/-5 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/scripts/shared_manifest.json` | M | +2/-2 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/scripts/test_verdict.py` | M | +152/-0 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/ENFORCEMENT.md` | M | +2/-2 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/SKILL.md` | M | +1/-1 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/scripts/sdlc_core.py` | M | +64/-5 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/scripts/shared_manifest.json` | M | +2/-2 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/scripts/test_verdict.py` | M | +152/-0 | REVIEW | review |
| `scripts/postinstall.js` | M | +4/-4 | REVIEW | review |
| `skills/agentic-sdlc-skill/ENFORCEMENT.md` | M | +22/-9 | REVIEW | review |
| `skills/agentic-sdlc-skill/SKILL.md` | M | +2/-2 | REVIEW | review |
| `skills/agentic-sdlc-skill/method.md` | M | +2/-1 | REVIEW | review |
| `skills/agentic-sdlc-skill/scripts/sdlc_core.py` | M | +64/-5 | REVIEW | review |
| `skills/agentic-sdlc-skill/scripts/shared_manifest.json` | M | +2/-2 | REVIEW | review |
| `skills/agentic-sdlc-skill/scripts/test_verdict.py` | M | +152/-0 | REVIEW | review |
| `ai_docs/reference/.sources/hooks-6222d1f3.md` | R | +164/-172 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/reference/GUIDE_hooks.md` | M | +40/-27 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/solutions/ANALYSIS_codex_hooks.md` | M | +1/-1 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/solutions/ANALYSIS_subagent_hooks.md` | M | +2/-2 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/solutions/ANALYSIS_verdict_per_prompt.md` | A | +347/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/solutions/ANALYSIS_working_model.md` | M | +1/-1 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/solutions/E2E_TEST_verdict_per_prompt.md` | A | +86/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/solutions/MERGE_REVIEW_verdict_per_prompt.md` | A | +101/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/strategic/architecture.md` | M | +2/-2 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/vision/rulings.md` | M | +1/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/audit/HANDOFF_verdict_per_prompt.md` | A | +13/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/audit/requests/REQUEST_verdict_per_prompt.md` | A | +110/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/audit/reviews/REVIEW_LOG.md` | M | +4/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_verdict_per_prompt/doctrine_replay.md` | A | +32/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_verdict_per_prompt/probe.py` | A | +192/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_verdict_per_prompt/shapes.py` | A | +78/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/audit/handoff.md` | M | +2/-1 | GENERATED | skip; rewritten by `index` (a CLEAN `check` proves it) or, for SHADOW_ mirrors, exported from devPNT |
| `ai_docs/memory/INDEX.md` | M | +9/-6 | GENERATED | skip; rewritten by `index` (a CLEAN `check` proves it) or, for SHADOW_ mirrors, exported from devPNT |
| `ai_docs/reference/INDEX.md` | M | +1/-1 | GENERATED | skip; rewritten by `index` (a CLEAN `check` proves it) or, for SHADOW_ mirrors, exported from devPNT |
| `ai_docs/strategic/features_history.md` | M | +1/-0 | GENERATED | skip; rewritten by `index` (a CLEAN `check` proves it) or, for SHADOW_ mirrors, exported from devPNT |

Totals: REVIEW 22 files (+911/-53); DESIGN 10 files (+745/-205); EVIDENCE 6 files (+429/-0); GENERATED 4 files (+13/-8)

## Already verified

- Design review (late): REVIEW_LOG 2026-12-21, `ANALYSIS_verdict_per_prompt.md (F-117), port
  onto 1.62.0`, FAIL → PASS, 2 rounds. The design's first reviews (as F-096) are the
  2026-11-13 rows.
- Closure review: REVIEW_LOG 2026-12-22, `F-117 closure`.
- Tests on the tree that became the commit: `unittest discover` agentic 997, kb 1545,
  mkt 1008, course 998, all OK; `node scripts/test_clients.js` rc 0; `probe.py` GREEN 28/28
  (RED 11 on main 3fd0b2cc); `shared_files.py` 39 shared files identical;
  `sdlc_check.py validate` 0 errors.
- Real transcript replay: ANALYSIS Diary, 2026-12-22.
- Owner decisions: REQUEST_verdict_per_prompt.md R1 (the fix), R3 (D1–D3), R5 (the port),
  R6 (ported design and D4, release of F-111 P1/P2's session clauses).

## Your judgement

- Deviation from the approved design: F-091 P4 and F-111 P1–P2 are partial releases, so
  their cells open `RELEASED for …` and the validator still recalls them; only F-085 P2
  parses as released.
- Accepted residuals (ANALYSIS §Residuals): Codex session scope; guides read before a
  compaction stay read; unknown or future user-record shapes fail open; dialog answers
  and image-only prompts do not reset; the refusal passes 250 characters with a
  `--docs-dir` name over 8 characters.
- CANNOT VERIFY: whether Codex writes `user`/`attachment` records; whether the client
  keeps `origin.kind` stable across versions.
- Owed: version, CHANGELOG and release (GUIDE_release.md), owner's.

## Merge notes

- Generated files (`features_history.md`, `reference/INDEX.md`, `memory/INDEX.md`,
  `audit/handoff.md`): on conflict regenerate with `sdlc_check.py index`, never by hand.
- `stale` exits 1 on audit-plan areas until `mark` runs.
- At the merge: ANALYSIS to COMPLETED, delete `audit/HANDOFF_verdict_per_prompt.md`, `index`.
- `claude/verdict-per-prompt` (origin) is superseded; its removal is the owner's.
- Hand `E2E_TEST_verdict_per_prompt.md` to the tester after the merge.
