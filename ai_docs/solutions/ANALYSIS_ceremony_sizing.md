---
id: F-105
feature: Ceremony sized to the unit - first step, the reviewer is resumed between the rounds of one review
description: F-105 - a field report (chatPNT M168) measured a simple capability spending about 1.5M subagent tokens before code; the first step removes one waste the doctrine leaves open, a scoped re-review started in a new context that rereads everything round 1 already read.
status: COMPLETED
level: L3
start_date: 2026-11-21
end_date: 2026-11-21
domain: code
---
# Feature Analysis: Ceremony sized to the unit (F-105)

## Objective

A field report from chatPNT (`REQUEST_ceremony_sizing.md#R1`; copy in
`harness_ceremony_sizing/REPORT_skill_token_efficiency_M168.md`) measured, on milestone M168,
about 365-446k tokens per design author and per deep reviewer (about 1.5M summed over its
four figures), three rounds per document, and no code at the end of the design. One of its
causes (5): every round starts a new reviewer that rereads the Vision, the design, the
source and the guides; «Riprendere lo stesso agente per il giro successivo ... ha dimezzato
il costo dei giri 2 e 3».

Scope (R2, R3): the waste first; the other causes are later steps, each asked again.
Mechanism: `dispatch.md` sends a subagent's own corrections back to it (r55, since 1.57.0),
and closes with "the independent review keeps its fresh context". `review.md` §Review-driven
corrections says what a scoped re-review receives, never who runs it. A requester reading
both can take "fresh" as "a new context every round": one of two cold readers did, quoting
that line (`harness_ceremony_sizing/raw_answers_v1.md`, reader A).

## Feature Vision

No feature Vision; serves `vision/project_vision.md` (v9, APPROVED).

- Goal «Scale process cost to risk ... Cost includes what the agent must read» and Actor
  *Solo developer* «Good UX = ceremony proportional to risk»: a reread buys no risk.
- Non-Goal "No ceremony ratchet": no new artifact. Added: one note in the REVIEW_LOG row when a
  new context runs a later round, one opening line in a resumed reviewer's verdict; removed: the reread of every input in rounds 2 and 3. L1 untouched; at L2 only
  a closure review that runs (security area or owner's request) is reached, at the same cost.
- Non-Goal 1 (not a work-management system): the rule chooses which context runs a round
  inside one review of one approved change; no order, holder or queue between units.

### Placement against the ruling ledger (before the prose)

Near r55 (a correction of a subagent's own work goes back to it, «never across roles»). FS1
widens which context runs a step to a second role, the reviewer: scope growth of an admitted
capability, re-ruled (r4). New row r64:

> | r64 | sends the scoped re-review of a review round to the reviewer that ran that round, by a further message where the client allows, instead of a new context that rereads the round's inputs; a new context only where the reviewer cannot be resumed, works from a compacted context (it says so opening its verdict), or the round moves tier; the author never reviews, the reviewer never receives the author's conversation | ADMIT | r4 growth of r55 to the review role. Distinction line from r55's «never across roles»: roles still never cross — the author's context never reviews and the reviewer's never authors; what r64 reuses is one role's own context across its rounds. Independence (`review.md` ladder) is from the author, unchanged. Non-Goal 1: inside one review of one approved change. Ceremony (Non-Goal 3): one note on fallback, one opening line in a resumed verdict; removes the rounds' reread | F-105 (real): field report of 2026-11-21 from chatPNT (REQUEST_ceremony_sizing.md R1, cause 5); replay old text red on C1, 1 of 2 (harness_ceremony_sizing/RESULTS.md) | owner: design approval of F-105 |

## Use Cases / User Needs

- **UC1 (owner, Solo developer)** — pays for a review once: rounds 2 and 3 verify the fixes
  without paying again for what round 1 read. Benefit: the Goal and Good UX above. Names:
  *reviewer*, *scoped re-review*, *round* — EXISTS (`review.md`); *further message to a
  subagent* — EXISTS (`dispatch.md` §Guides a subagent must read).

## Functional Spec

- **FS1** — When a review round ends FAIL, or PASS with findings the author then fixes, and
  the client can send a further message to a subagent it started, the scoped re-review is
  sent to the reviewer that ran the round before.
- **FS2** — A new context runs the round only when: the client has no such facility; the
  reviewer no longer answers; its context was compacted; or the round moves to another
  tier. A resumed reviewer opens its verdict saying whether it still holds the inputs as it
  read them; a compacted one's verdict does not count. The review log's notes name the case
  when a new context runs.
- **FS3** — The author is never the reviewer, and a reviewer is never handed the author's
  conversation: unchanged.
- Acceptance: a requester given the doctrine and a round-1 FAIL sends round 2 to the
  reviewer of round 1; under the old text it does not reliably do so.

## Interface Contract

The surfaces are the doctrine the agent loads and the two texts it produces at a round.

- **UC1, flow** — requester (author session) → the round-1 reviewer, resumed by a further
  message carrying the original findings, the resolutions and the corrected sections → the
  reviewer's per-finding verdict, opened by its context state → the requester.
- **Feedback** — resume not possible (no facility, no answer): the requester starts a new
  context at the same tier and the row's notes say so; reviewer compacted: its opening line
  says so, the verdict is discarded, a new context runs the round.
- **Perceived by the owner** — the REVIEW_LOG row's notes name the fallback case
  when there is one; one row per review. Idiom reused: `dispatch.md`'s further message.

## Capability Ledger

| Capability | Ruling | Where |
|---|---|---|
| Send a further message to a subagent the session started | EXISTS | `dispatch.md` §Guides a subagent must read, "A correction goes to the context that holds the guides" |
| Scoped re-review of a correction | EXISTS | `review.md` §Review-driven corrections |
| Choosing the context that runs a later round | INADEQUATE | stated for the author, unstated for the reviewer; closed by FS1-FS2 |

## Guide check
- No guide covers review rounds (`GUIDE_skill_family_changes.md`: copies count once); none due.

## Impact

| Path | Change | Why |
|---|---|---|
| `skills/agentic-sdlc-skill/review.md` | MODIFY §Review-driven corrections: one paragraph, FS1-FS2 | owning definition of the scoped re-review |
| `skills/agentic-sdlc-skill/dispatch.md` | MODIFY the "Never across roles" sentence | removes the "fresh context" reading; points at `review.md` |
| `skills/agentic-sdlc-skill/scripts/test_skill_invariants.py` | MODIFY: one test pinning FS1-FS2 and the pointer | invariant guard |
| `distributions/*/skills/*/` copies of the three files above | identical copies | counted once (`GUIDE_skill_family_changes.md`) |
| `scripts/shared_manifest.json` in the four trees | regenerated hashes | tool-verified copies |
| `ai_docs/vision/rulings.md` | ADD row r64 | precedent placement above |
| `ai_docs/strategic/skill_family_agent_workflows.md` | MODIFY the F-100 sentence on review context | derived document restating the rewritten line |
| `README.md` | checked, not edited | line 42 stays true |
| `ai_docs/solutions/E2E_TEST_ceremony_sizing.md`, `MERGE_REVIEW_ceremony_sizing.md` | ADD at closure | L3 closure documents |
| `CHANGELOG.md` and the three distribution CHANGELOGs | one line each, at release | released entries are immutable; new version |
| `ai_docs/solutions/harness_ceremony_sizing/` | ADD replay | Execute-Before-Specify |

### Preservation constraints

| Id | Symbol | Consumers | Must stay true |
|---|---|---|---|
| P1 | `dispatch.md` block "A correction goes to the context that holds the guides" | `test_skill_invariants.py` (anchors "further message", "fresh context", "compacted", "Never across roles") | every anchor still present in the block |
| P2 | `review.md` §Review-driven corrections | `dispatch.md` §Review slots, SKILL.md §5, the other three lenses' copies | the round stays inside the cap of 3 and stays one REVIEW_LOG row |
| P3 | independence ladder (`review.md` §When a review is due) | every review request | rung 1 for round 1 unchanged; the author never reviews |

## Security and Threat Model

- **T1 — anchoring: a resumed reviewer only re-checks its own findings and misses breakage
  the fix introduced.** Mitigated by the existing rule: the scoped round "also checks the
  correction itself for new blocker-level breakage" (unchanged text).
- **T2 — contamination: resuming lets the author's view reach the reviewer.** The message
  carries the findings, the resolutions and the corrected sections only, the same inputs a
  new context gets today; FS3 keeps the author's conversation out.
- **T3 — a compacted reviewer judges from a summary and reports as a full review.** FS2: the
  reviewer states its context state opening the verdict; a compacted one's verdict does not
  count. Residual: a reviewer unaware of its own compaction cannot report it.
- No input, credential, network or filesystem surface changes.

## Action Plan

1. Replay red on old, green on the candidate (done; committed after the owner's approval, R4).
2. Design review to PASS, rounds after the first to the same reviewer; owner's approval.
3. Row r64, derived document, distribution copies, manifests, invariant test, battery.
4. Closure: E2E script, closure review, MERGE_REVIEW, CHANGELOG at release.

## Test Strategy

- Replay (`harness_ceremony_sizing/`, `build_replay.py`, criterion C1 of `CRITERIA.md`): red
  on old, green on new, two readers each.
- `test_skill_invariants.py` pins FS1-FS2 and the pointer; P1 anchors pass; full battery and `check`.

## Diary

- 2026-11-21 — Opened (R1), narrowed to the waste (R2, R3). Replay red on old (1 of 2),
  green on new (2 of 2). Design review round 1 FAIL: precedent placement, derived document.
  Rounds 2-3 PASS, same reviewer resumed (+14k, +3.5k tokens). Owner approved (R4). Implemented,
  four batteries OK; closure review PASS (provisional, 4 WARN fixed in a scoped round).
