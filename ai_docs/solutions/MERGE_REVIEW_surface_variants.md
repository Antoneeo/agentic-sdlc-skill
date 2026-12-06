---
feature: F-112
analysis: ANALYSIS_surface_variants.md
base: main
---
# Merge review: surface variants and review-driven fixes

## Purpose
Close four gaps that let a design pass every gate while incomplete, measured on chatPNT M155
(REQUEST R1, R2): the variant set and data grounding in the Interface Contract, a capability
added after the Capability Ledger re-ruled by `architect.md` §4, dependants listed before a
behaviour-changing correction, and a split question when two consecutive review rounds fail in
one area. Vision v11: maintenance of shipped gates (Core Problem, myopia; Goal "divergence
visible before implementation"). Opened as F-083; renumbered because that id was taken.

## What to review
Run `python skills/agentic-sdlc-skill/scripts/sdlc_check.py review-map --root .` for the file
map. The doctrine is five insertions and one amended clause:
- `skills/agentic-sdlc-skill/templates.md` — Use Cases gate comment (one sentence), Interface
  Contract item 1 (variant set) and item 4 (kinds of data).
- `skills/agentic-sdlc-skill/review.md` (shared ×4, byte-identical) — IC clause (two findings),
  Capability Ledger clause (late capability), "Propose a split when one area keeps failing"
  after the re-anchor rule, §Review-driven corrections ("ONLY the correction" amended, dependants
  paragraph).
- `skills/agentic-sdlc-skill/architect.md` §4, `SKILL.md` Phase 3 (one clause).
- `scripts/test_skill_invariants.py` (shared ×4): `F112_SurfaceVariants`, six pins; three skip in
  the sibling lenses. Manifests regenerated ×4.
- `ai_docs/strategic/skill_family_agent_workflows.md`: one clause (derived document).

## What was verified, by which gate
- Design review (deep, 3 rounds): FAIL → PASS; REVIEW_LOG 2026-12-06 row "ANALYSIS_surface_variants.md".
- Owner design approval and cost (~2.7–2.8 KB against R4's ~1.5 KB): REQUEST R6.
- Closure review (deep, 2 rounds): PASS; REVIEW_LOG 2026-12-06 row "F-112 surface variants".
- Replay `harness_surface_variants/replay.py`: RED on main, GREEN on this branch (all five rules,
  controls silent).
- Batteries: code 914, kb 1467, mkt 930, course 920 — green. `sdlc_check.py check`: CLEAN.
- BC2 (real chatPNT surface, one run per text): baseline left the Studio cell unstated, candidate
  stated all three cells — direction for FS1 only.

## What only a human can judge
- Whether the variant table stays proportional in practice (E2E S1) rather than becoming a form.
- Whether the split question after two rounds in one area is asked at the right moment (E2E S5, S6).
- Residual: in Hybrid, devPNT's D-IC checklist lacks the two new findings until the separate devPNT
  unit (R3).
- Human tester script: `E2E_TEST_surface_variants.md` (S1–S6, R1–R3).
