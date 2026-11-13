---
feature: F-096
analysis: ANALYSIS_verdict_per_prompt.md
base: main
---
# Merge review: a router verdict counts only after the user's latest message

## Purpose

On Claude Code the verdict hook now accepts a guide-router verdict only when the agent
wrote it after the user's latest message, so a new request in a long session can no
longer be edited on a verdict written for earlier work (ANALYSIS §Feature Vision:
anti-myopia). Codex keeps session scope (D2).

## What to review

`sdlc_check.py review-map --root . --base HEAD`, run on the uncommitted tree before the
commit (base 1e7941e):

| Path | Status | +/- | Class | What to do |
|---|---|---|---|---|
| `distributions/{course-creator,kb-agentic-skill,mkt-agentic-sdlc}/…/ENFORCEMENT.md` | M | +2/-2 each | REVIEW | review |
| `distributions/{…}/SKILL.md` | M | +1/-1 each | REVIEW | review |
| `distributions/{…}/scripts/sdlc_core.py` | M | +58/-5 each | REVIEW | review (identical to the agentic copy) |
| `distributions/{…}/scripts/shared_manifest.json` | M | +2/-2 each | REVIEW | review |
| `distributions/{…}/scripts/test_verdict.py` | M | +131/-0 each | REVIEW | review (identical to the agentic copy) |
| `scripts/postinstall.js` | M | +4/-4 | REVIEW | review |
| `skills/agentic-sdlc-skill/ENFORCEMENT.md` | M | +21/-8 | REVIEW | review |
| `skills/agentic-sdlc-skill/SKILL.md` | M | +2/-2 | REVIEW | review |
| `skills/agentic-sdlc-skill/scripts/sdlc_core.py` | M | +58/-5 | REVIEW | review |
| `skills/agentic-sdlc-skill/scripts/shared_manifest.json` | M | +2/-2 | REVIEW | review |
| `skills/agentic-sdlc-skill/scripts/test_verdict.py` | M | +131/-0 | REVIEW | review |
| `ai_docs/reference/.sources/hooks-933a30f5.md` | R | +87/-11 | DESIGN | read the changed parts |
| `ai_docs/reference/GUIDE_hooks.md` | M | +31/-23 | DESIGN | read the changed parts |
| `ai_docs/solutions/ANALYSIS_codex_hooks.md` | M | +1/-1 | DESIGN | read the changed parts |
| `ai_docs/solutions/ANALYSIS_verdict_per_prompt.md` | A | +347/-0 | DESIGN | read |
| `ai_docs/solutions/ANALYSIS_working_model.md` | M | +1/-1 | DESIGN | read the changed parts |
| `ai_docs/solutions/E2E_TEST_verdict_per_prompt.md` | A | +85/-0 | DESIGN | read |
| `ai_docs/strategic/architecture.md` | M | +2/-2 | DESIGN | read the changed parts |
| `ai_docs/vision/rulings.md` | M | +1/-0 | DESIGN | read r45 |
| `ai_docs/audit/requests/REQUEST_verdict_per_prompt.md` | A | +61/-0 | EVIDENCE | spot-check |
| `ai_docs/audit/reviews/REVIEW_LOG.md` | M | +2/-0 | EVIDENCE | spot-check |
| `ai_docs/solutions/harness_verdict_per_prompt/{doctrine_replay.md,probe.py,shapes.py}` | A | +300/-0 | EVIDENCE | spot-check |
| `ai_docs/memory/INDEX.md`, `ai_docs/reference/INDEX.md`, `ai_docs/strategic/features_history.md` | M | +9/-6 | GENERATED | skip |

The three lens rows stand for three files each; the full per-file table is the command's
output. The REVIEW_LOG and this file were added after the map was printed.

## Already verified

- Design review: REVIEW_LOG 2026-11-13, `ANALYSIS_verdict_per_prompt.md (F-096)`,
  design, FAIL → FAIL → PASS, 3 rounds; covered the ANALYSIS, probe and shapes harness.
- Closure review: REVIEW_LOG 2026-11-13, `F-096 implementation, tests, doctrine`,
  closure, PASS → PASS, 2 rounds; covered every REVIEW and DESIGN row above, the
  doctrine replay and the E2E script.
- Tests, rerun after the last code change, on the working tree that became the commit:
  `unittest discover` agentic 646, kb 959, mkt 634, course 652, all OK;
  `node scripts/test_clients.js` 76/76; `probe.py` GREEN 27/27 (RED 11/27 on 1e7941e);
  `shared_files.py` 33 shared files identical; `sdlc_check.py validate` rc 0.
- Live: the branch package installed globally; on the real field transcript the
  installed hook denies after the owner's message and is silent once the verdict line
  follows (ANALYSIS Diary).
- Owner decisions: REQUEST_verdict_per_prompt.md R1 (the fix), R3 (D1 cost and ruling
  r45, D2 Codex scope, D3 release of F-085 P2 and F-091 P4's Claude clause, design).

## Your judgement

- Deviations from the approved design: none. The GUIDE_hooks snapshot was re-captured in
  full (three excerpts were already stale before this unit) and renamed to its hash.
- Accepted residuals (ANALYSIS §Residuals): Codex session scope; guides read before a
  compaction stay read; unknown or future user-record shapes fail open; dialog answers
  do not reset; image-only prompts do not reset; the refusal passes 250 characters with
  a `--docs-dir` name over 8 characters.
- CANNOT VERIFY: whether Codex writes `user`/`attachment` records; whether the client
  keeps `origin.kind` stable across versions.
- Owed: version and release (GUIDE_release.md), owner's.

## Merge notes

- Generated files (`features_history.md`, `reference/INDEX.md`, `memory/INDEX.md`,
  `audit/handoff.md`): on conflict regenerate with `sdlc_check.py index`, never by hand.
- `stale` exits 1 on audit-plan areas, as on the base; re-run `mark` at release.
- The ANALYSIS stays IN_PROGRESS until the release; set it COMPLETED in the release
  commit.
- Hand `E2E_TEST_verdict_per_prompt.md` to the tester after the merge.
- The developer machine has this branch's package installed globally (version label
  1.55.0); `npm install -g @antoneeo/agentic-sdlc-skill@1.55.0` restores the published one.
