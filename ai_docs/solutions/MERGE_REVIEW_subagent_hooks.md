---
feature: F-111
analysis: ANALYSIS_subagent_hooks.md
base: main
---
# Merge review: the edit hook checks subagents too

## Purpose
A subagent's edit is refused until it has read whole every guide its orchestrator named
to it (brief or later message), on Claude Code and in Codex `apply_patch`; on Claude
Code the constraint recall reaches it through its orchestrating session. Removes r34's
residual "edits through a subagent are not checked" (ANALYSIS §Objective; Vision
Success Signal 4, *Guides actually reach the work*).

## What to review
# Review map -- 41 files against main (merge-base b479da82ec41)

| Path | Status | +/- | Class | What to do |
|---|---|---|---|---|
| `CHANGELOG.md` | M | +1/-0 | REVIEW | review |
| `distributions/course-creator/CHANGELOG.md` | M | +1/-0 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/ENFORCEMENT.md` | M | +2/-1 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/scripts/sdlc_core.py` | M | +191/-62 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/scripts/shared_manifest.json` | M | +3/-3 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/scripts/test_constraints.py` | M | +18/-2 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/scripts/test_verdict.py` | M | +224/-6 | REVIEW | review |
| `distributions/kb-agentic-skill/CHANGELOG.md` | M | +1/-0 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/ENFORCEMENT.md` | M | +2/-1 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/scripts/sdlc_core.py` | M | +191/-62 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/scripts/shared_manifest.json` | M | +3/-3 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/scripts/test_constraints.py` | M | +18/-2 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/scripts/test_verdict.py` | M | +224/-6 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/CHANGELOG.md` | M | +1/-0 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/ENFORCEMENT.md` | M | +2/-1 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/scripts/sdlc_core.py` | M | +191/-62 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/scripts/shared_manifest.json` | M | +3/-3 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/scripts/test_constraints.py` | M | +18/-2 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/scripts/test_verdict.py` | M | +224/-6 | REVIEW | review |
| `skills/agentic-sdlc-skill/ENFORCEMENT.md` | M | +22/-10 | REVIEW | review |
| `skills/agentic-sdlc-skill/method.md` | M | +6/-4 | REVIEW | review |
| `skills/agentic-sdlc-skill/scripts/sdlc_core.py` | M | +191/-62 | REVIEW | review |
| `skills/agentic-sdlc-skill/scripts/shared_manifest.json` | M | +3/-3 | REVIEW | review |
| `skills/agentic-sdlc-skill/scripts/test_constraints.py` | M | +18/-2 | REVIEW | review |
| `skills/agentic-sdlc-skill/scripts/test_verdict.py` | M | +224/-6 | REVIEW | review |
| `ai_docs/audit/audit_plan.md` | M | +3/-3 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/audit/known_defects.md` | M | +1/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/reference/GUIDE_hooks.md` | M | +8/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/solutions/ANALYSIS_subagent_hooks.md` | A | +296/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/solutions/E2E_TEST_subagent_hooks.md` | A | +96/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/solutions/SPIKE_subagent_hook_payload.md` | A | +57/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/strategic/architecture.md` | M | +2/-2 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/vision/rulings.md` | M | +1/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/audit/HANDOFF_subagent_hooks.md` | A | +19/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/audit/requests/REQUEST_subagent_hooks.md` | A | +42/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/audit/reviews/REVIEW_LOG.md` | M | +3/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_subagent_hooks/CODEX_SOURCE.md` | A | +57/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_subagent_hooks/probe_subagent_verdict.py` | A | +40/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/audit/handoff.md` | M | +1/-0 | GENERATED | skip; rewritten by `index` (a CLEAN `check` proves it) or, for SHADOW_ mirrors, exported from devPNT |
| `ai_docs/memory/INDEX.md` | M | +6/-3 | GENERATED | skip; rewritten by `index` (a CLEAN `check` proves it) or, for SHADOW_ mirrors, exported from devPNT |
| `ai_docs/strategic/features_history.md` | M | +1/-0 | GENERATED | skip; rewritten by `index` (a CLEAN `check` proves it) or, for SHADOW_ mirrors, exported from devPNT |

Totals: REVIEW 25 files (+1782/-309); DESIGN 8 files (+464/-5); EVIDENCE 5 files (+161/-0); GENERATED 3 files (+8/-3)

## Already verified
- Design review: round 1 PASS with 10 WARN, round 2 (Codex, scoped) PASS with 4 WARN, all addressed (REVIEW_LOG 2026-12-05).
- Codex facts read from Codex source rust-v0.159.2 (`harness_subagent_hooks/CODEX_SOURCE.md`), owner's choice R4; payload struct checked directly.
- Owner design approval and cost: REQUEST R5.
- Red first: ten tests red on the baseline; the probe red on the baseline, green after (`harness_subagent_hooks/probe_subagent_verdict.py`).
- Real transcript: a Haiku subagent's partial read refused, whole read silent; it exposed the coordinator meta record (fixed, test red without the fix).
- Closure review: PASS, 4 WARN fixed, Claude meta exclusions settled on real transcripts (REVIEW_LOG 2026-12-05).
- Suites, `shared_files.py` (37 identical) and `check` CLEAN on the final commit: see the diary's last entry.

## Your judgement
- The Codex leg is verified from source and synthetic rollouts only; E2E S5 is its first live run. If Codex's own context is not recognized there, the Codex leg ships silent (design, R5).
- Cost (R5, r81): ~0.2–0.5 s per subagent edit, zero tokens when compliant; a guide named in passing must be read whole; a Codex fork-spawned subagent also inherits guides named in the parent's messages.
- `transcript_events` was dedented onto the shared `_transcript_lines` reader: behaviour-identical per the closure review, but it is most of the `sdlc_core.py` diff.
- Deviation from the design: the sibling `ENFORCEMENT.md` files carried no residual sentence, so each got one sentence on the subagent check.
- Owed: merge into main; install and run the E2E; release (with F-110 increment 2 or alone).

## Merge notes
Generated files (`INDEX.md`, `memory/INDEX.md`, `audit/handoff.md`): regenerate with `index`, never resolve by hand. After a squash or rebase merge, re-mark on main. E2E script: `solutions/E2E_TEST_subagent_hooks.md`.
