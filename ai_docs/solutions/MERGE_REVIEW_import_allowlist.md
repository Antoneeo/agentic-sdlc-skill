---
feature: F-102
analysis: ANALYSIS_import_allowlist.md
base: main
---
# Merge review: import accepts only knowledge

## Purpose

`import` wrote every file a bundle carried under the receiver's docs root, so a colleague's
bundle could bring a Vision, a CURRENT guide or a HANDOFF into your project (REQUEST R1). It now
writes only flat topics and corpus files and refuses anything else whole, naming each file and
its reason. `graph`/`check` warns on, and `export` notes, a claim source outside the corpus,
where it can still be fixed. Design approved by the owner (R4).

## What only a human can judge

1. KBs whose claims cite project files directly (an ADR, a guide) now get a `check` warning
   and their bundles are refused on import. Re-citing from the corpus changes those claim
   ids. You accepted this at approval; the warning never fails a run.
2. The CHANGELOG tells people who imported someone else's bundle to look anywhere under
   `ai_docs/`, `README.md` included, for files they did not write. Check the wording is
   what you want to publish.
3. Receivers on ≤1.57.0 stay unprotected until they update.

## What was verified, by which gate

- 19 new tests in kb `test_claim_ledger.py` (`TL_F102_ImportAllowlist`): 13 of the first 16
  fail on 1.57.0; the other three guard behaviour that must not change or regressions from
  the first draft.
- Probe `harness_import_allowlist/probe.sh`: `[L]` lands as before; `[N]` warned and
  noted, nothing imported; `[T]` three files named, nothing imported. On 1.57.0 all of them
  land.
- Batteries: code 697, kb 1029, mkt 713, course 703; `node scripts/test_clients.js` 76/76;
  the four `knowledge.py` copies are identical (34 shared files ok).
- Design review: FAIL, then FAIL, then PASS. Closure review: PASS with 6 WARN, all fixed,
  then PASS on the scoped re-review. Rows in REVIEW_LOG.

## Not done

No version bump, tag, push or publish: release follows GUIDE_release.md when you merge.
The E2E script (`E2E_TEST_import_allowlist.md`) runs after install. The AC4 case and
trailing-dot variants were tested on the predicate only: Windows cannot create them as
real files.

## What to review

| Path | Status | +/- | Class | What to do |
|---|---|---|---|---|
| `CHANGELOG.md` | M | +6/-0 | REVIEW | review |
| `distributions/course-creator/CHANGELOG.md` | M | +6/-0 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/scripts/knowledge.py` | M | +101/-3 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/scripts/shared_manifest.json` | M | +1/-1 | REVIEW | review |
| `distributions/kb-agentic-skill/CHANGELOG.md` | M | +6/-0 | REVIEW | review |
| `distributions/kb-agentic-skill/README.md` | M | +1/-1 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/portability.md` | M | +24/-4 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/scripts/knowledge.py` | M | +101/-3 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/scripts/shared_manifest.json` | M | +1/-1 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/scripts/test_claim_ledger.py` | M | +281/-0 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/CHANGELOG.md` | M | +6/-0 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/scripts/knowledge.py` | M | +101/-3 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/scripts/shared_manifest.json` | M | +1/-1 | REVIEW | review |
| `skills/agentic-sdlc-skill/scripts/knowledge.py` | M | +101/-3 | REVIEW | review |
| `skills/agentic-sdlc-skill/scripts/shared_manifest.json` | M | +1/-1 | REVIEW | review |
| `ai_docs/solutions/ANALYSIS_import_allowlist.md` | A | +303/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/solutions/E2E_TEST_import_allowlist.md` | A | +68/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/solutions/MERGE_REVIEW_import_allowlist.md` | A | +47/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/strategic/architecture.md` | M | +1/-1 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/audit/requests/REQUEST_import_allowlist.md` | A | +54/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/audit/reviews/REVIEW_LOG.md` | M | +2/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_import_allowlist/probe.sh` | A | +42/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/memory/INDEX.md` | M | +3/-1 | GENERATED | skip; rewritten by `index` (a CLEAN `check` proves it) or, for SHADOW_ mirrors, exported from devPNT |
| `ai_docs/strategic/features_history.md` | M | +1/-0 | GENERATED | skip; rewritten by `index` (a CLEAN `check` proves it) or, for SHADOW_ mirrors, exported from devPNT |

Totals: REVIEW 15 files (+738/-21); DESIGN 4 files (+419/-1); EVIDENCE 3 files (+98/-0); GENERATED 2 files (+4/-1)
