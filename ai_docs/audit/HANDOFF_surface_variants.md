---
workstream: F-112 Surface variants and review-driven fixes
level: L3
branch: claude/f112-surface-variants
status: IN_PROGRESS
since: 2026-10-25
next: Closure: E2E script, closure review, merge brief.
details: audit/requests/REQUEST_surface_variants.md
updated: 2026-12-06
---

## Resume state

Opened at the owner's request (REQUEST_surface_variants.md R1, R2). Four doctrine
changes, motivated by chatPNT milestone M155 (2a / 2a bis): a variant set derived
from code in the Interface Contract; EXISTS/NEW grounding for data and labels a
contract shows; architect §4 re-run for a capability added after the Ledger;
review-driven fixes preceded by consumer enumeration, plus a split proposal when the
round cap is reached with blockers clustered in one area.

Motivating evidence, read-only, in the chatPNT repository: its
`ai_docs/audit/reviews/REVIEW_LOG.md` (M155.A2 rows, 2026-10-25) and
`ai_docs/solutions/INVENTORY_m155_w2_chat_rooms.md` §7. The §7 matrix enumerated
controls × role; the blockers sat on the axes it did not have (context: chat without
a Room; width: the `d-xl-none` panel at ≥1200px).

## Next command

Design review (deep) of the ANALYSIS + `harness_surface_variants/PROPOSED_TEXT.md`;
then present the design to the owner (cost ≈ 2.0 KB vs R4's ≈ 1.5 KB). Resumed
2026-12-06 (R5); replay RED on main; BC2 discriminates (baseline RED, candidate GREEN).
