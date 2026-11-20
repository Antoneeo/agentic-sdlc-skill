---
feature: F-101
analysis: ANALYSIS_workarea_collaborator.md
base: main
---
# Merge review: the agent home

## Purpose

A person's agent home — the folder holding their projects and documents — becomes the
boundary of their own agent's memory: one session there sees every project, a session
inside a project also sees the person's guides, units stay in the project their work
touches, modules carry guides set aside until accepted, and unit ids can carry the
person's initials. The person never edits or moves a file: the agent asks, records and
acts (ANALYSIS Objective; owner R13, R18–R20).

## What to review

# Review map -- 82 files against main (merge-base d0311dd76d77)

| Path | Status | +/- | Class | What to do |
|---|---|---|---|---|
| `CHANGELOG.md` | M | +5/-0 | REVIEW | review |
| `README.md` | M | +2/-0 | REVIEW | review |
| `distributions/course-creator/CHANGELOG.md` | M | +5/-0 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/ENFORCEMENT.md` | M | +3/-1 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/guides.md` | M | +9/-0 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/memory.md` | M | +39/-1 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/scripts/knowledge.py` | M | +356/-44 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/scripts/sdlc_core.py` | M | +927/-39 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/scripts/shared_files.py` | M | +1/-0 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/scripts/shared_manifest.json` | M | +6/-5 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/scripts/test_agent_home.py` | A | +890/-0 | REVIEW | review |
| `distributions/course-creator/skills/course-creator/templates.md` | M | +1/-1 | REVIEW | review |
| `distributions/kb-agentic-skill/CHANGELOG.md` | M | +5/-0 | REVIEW | review |
| `distributions/kb-agentic-skill/README.md` | M | +3/-1 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/ENFORCEMENT.md` | M | +3/-1 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/SKILL.md` | M | +1/-1 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/distillation.md` | M | +2/-0 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/guides.md` | M | +9/-0 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/memory.md` | M | +39/-1 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/portability.md` | M | +27/-3 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/scripts/knowledge.py` | M | +356/-44 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/scripts/sdlc_core.py` | M | +927/-39 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/scripts/shared_files.py` | M | +1/-0 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/scripts/shared_manifest.json` | M | +6/-5 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/scripts/test_agent_home.py` | A | +890/-0 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/scripts/test_claim_ledger.py` | M | +357/-2 | REVIEW | review |
| `distributions/kb-agentic-skill/skills/kb-agentic-skill/templates.md` | M | +3/-1 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/CHANGELOG.md` | M | +5/-0 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/README.md` | M | +2/-0 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/ENFORCEMENT.md` | M | +3/-1 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/SKILL.md` | M | +1/-1 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/guides.md` | M | +9/-0 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/memory.md` | M | +39/-1 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/scripts/knowledge.py` | M | +356/-44 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/scripts/sdlc_core.py` | M | +927/-39 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/scripts/shared_files.py` | M | +1/-0 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/scripts/shared_manifest.json` | M | +6/-5 | REVIEW | review |
| `distributions/mkt-agentic-sdlc/skills/mkt-agentic-sdlc/scripts/test_agent_home.py` | A | +890/-0 | REVIEW | review |
| `scripts/lib.js` | M | +3/-2 | REVIEW | review |
| `skills/agentic-sdlc-skill/ENFORCEMENT.md` | M | +3/-1 | REVIEW | review |
| `skills/agentic-sdlc-skill/SKILL.md` | M | +2/-0 | REVIEW | review |
| `skills/agentic-sdlc-skill/guides.md` | M | +9/-0 | REVIEW | review |
| `skills/agentic-sdlc-skill/memory.md` | M | +39/-1 | REVIEW | review |
| `skills/agentic-sdlc-skill/scripts/knowledge.py` | M | +356/-44 | REVIEW | review |
| `skills/agentic-sdlc-skill/scripts/sdlc_core.py` | M | +927/-39 | REVIEW | review |
| `skills/agentic-sdlc-skill/scripts/shared_files.py` | M | +1/-0 | REVIEW | review |
| `skills/agentic-sdlc-skill/scripts/shared_manifest.json` | M | +6/-5 | REVIEW | review |
| `skills/agentic-sdlc-skill/scripts/test_agent_home.py` | A | +890/-0 | REVIEW | review |
| `skills/agentic-sdlc-skill/templates.md` | M | +3/-1 | REVIEW | review |
| `ai_docs/README.md` | M | +3/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/audit/audit_plan.md` | M | +4/-4 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/solutions/ANALYSIS_workarea_collaborator.md` | A | +720/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/solutions/E2E_TEST_workarea_collaborator.md` | A | +98/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/solutions/MERGE_REVIEW_workarea_collaborator.md` | A | +62/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/strategic/architecture.md` | M | +2/-2 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/strategic/skill_family_agent_workflows.md` | M | +3/-1 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/vision/rulings.md` | M | +6/-0 | DESIGN | reference the code is checked against; read the changed parts (the brief states which review covered them) |
| `ai_docs/audit/requests/REQUEST_workarea_collaborator.md` | A | +189/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/audit/reviews/REVIEW_LOG.md` | M | +4/-1 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_workarea_collaborator/orient_baseline_agent_home_no.txt` | A | +35/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_workarea_collaborator/probe.sh` | A | +22/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_workarea_collaborator/probe_export_ids.sh` | A | +16/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_workarea_collaborator/workarea/README.md` | A | +13/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_workarea_collaborator/workarea/ai_docs/README.md` | A | +4/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_workarea_collaborator/workarea/ai_docs/audit/HANDOFF_projA_payments.md` | A | +10/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_workarea_collaborator/workarea/ai_docs/audit/requests/REQUEST_projA_payments.md` | A | +10/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_workarea_collaborator/workarea/ai_docs/reference/GUIDE_personal_style.md` | A | +10/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_workarea_collaborator/workarea/ai_docs/solutions/ANALYSIS_projA_payments.md` | A | +15/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_workarea_collaborator/workarea/ai_docs/topics/pricing.md` | A | +6/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_workarea_collaborator/workarea/kb/contratti/rinnovo.md` | A | +1/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_workarea_collaborator/workarea/kb/prezzi.md` | A | +1/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_workarea_collaborator/workarea/notes/2026-11-19.md` | A | +1/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_workarea_collaborator/workarea/projA/ai_docs/README.md` | A | +4/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_workarea_collaborator/workarea/projA/ai_docs/audit/HANDOFF_login.md` | A | +9/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_workarea_collaborator/workarea/projA/ai_docs/reference/GUIDE_personal_style.md` | A | +10/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_workarea_collaborator/workarea/projA/src/app.py` | A | +1/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_workarea_collaborator/workarea/projB/ai_docs/README.md` | A | +4/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_workarea_collaborator/workarea/projB/src/main.py` | A | +1/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_workarea_collaborator/workarea/projC/ai_docs/README.md` | A | +1/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/solutions/harness_workarea_collaborator/workarea/projC/mkt_docs/README.md` | A | +1/-0 | EVIDENCE | spot-check that what the brief cites exists (verdicts, owner statements); do not re-review |
| `ai_docs/memory/INDEX.md` | M | +7/-4 | GENERATED | skip; rewritten by `index` (a CLEAN `check` proves it) or, for SHADOW_ mirrors, exported from devPNT |
| `ai_docs/strategic/features_history.md` | M | +1/-0 | GENERATED | skip; rewritten by `index` (a CLEAN `check` proves it) or, for SHADOW_ mirrors, exported from devPNT |

Totals: REVIEW 49 files (+9351/-373); DESIGN 8 files (+898/-7); EVIDENCE 23 files (+368/-1); GENERATED 2 files (+8/-4)

## Already verified

- Design review: rounds 1–3 FAIL → FAIL → PASS; after the owner's correction R13/R14,
  rounds 4–5 FAIL → PASS (provisional) → PASS (REVIEW_LOG rows of 2026-11-20, deep, Fable).
  Covered the ANALYSIS and request record.
- Owner decisions: design approved R21 «approvo»; rulings R11–R20 in
  `audit/requests/REQUEST_workarea_collaborator.md`.
- Closure code review: FAIL (1 BLOCK, 5 WARN) → PASS on the scoped re-review, with hand
  checks on fixture copies and real Windows junctions (REVIEW_LOG row of 2026-11-20, code,
  deep, Opus). Covered the code, tests and doctrine of `a33811fd..539508f0`.
- Batteries at `48595182` (re-checked after `539508f0`): code 745, kb 1098, mkt 761,
  course 751 OK; `node scripts/test_clients.js` 76/76; `shared_files.py` 35 identical;
  `check` CLEAN at the closure commit.
- Probes: `harness_workarea_collaborator/probe.sh` [A] [Q] [B] [G] green, [H] "none";
  `probe_export_ids.sh` [D] lists the guide, [E] `F-AP-101` matched.
- Not covered by a review: the E2E script and this brief (written after the review).

## Your judgement

- Deviations from the approved design, each recorded in the ANALYSIS Diary and accepted by
  the closure review: an unprefixed id re-minted under a prefix starts the person's
  sequence at 001; the `unit_prefix` error fires only in a declared agent home; folders
  starting with "." are never projects; `kb_time_cycle` skips every dot-folder, so
  `reference/.sources/` snapshots leave the time cycle too; FS4 counts a workstream id as
  taken; FS7 allows guides-only modules.
- Accepted residuals: "decide later" on a set-aside guide re-asks each session (your
  approval R21); colleagues on older versions do not recognise `F-AP-101` (CHANGELOG says
  to update first); receivers on 1.57.0 refuse version-2 modules (`--no-guides`); the
  person's answers are guarded by doctrine, not code (T10).
- CANNOT VERIFY: link/junction refusals tested on Windows junctions only, not POSIX
  symlinks; `init.js` is not run by the Python battery (the AC1 "after init" case writes
  the README by hand).
- Decisions still owed: merge into main, release and version — yours.

## Merge notes

Fast-forward onto `main` (`d0311dd7`) if nothing landed since; otherwise regenerate the
generated files with `sdlc_check.py index`, never resolve them by hand, and re-run `mark`
after a squash merge. The branch `refs/heads/feat/author-attribution` (F-103) touches the
same doctrine and CHANGELOG files: whichever merges second needs a CHANGELOG and README
merge by hand and a fresh `index`. Hand `E2E_TEST_workarea_collaborator.md` to whoever
tests after install.
