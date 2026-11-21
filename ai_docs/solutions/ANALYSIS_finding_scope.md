---
id: F-106
feature: Scope of review findings - how far the fix of a defect that predates the change reaches, and where a deferred one goes
description: F-106 - in chatPNT M168 reviews found real defects around a simple capability and each became a question and then scope; the design rules how far a fix reaches (the change's own path; evident fixes now; the rest a declared residual shown at design approval).
status: COMPLETED
level: L3
start_date: 2026-11-21
end_date: 2026-11-21
domain: code
---
# Feature Analysis: Scope of review findings (F-106)

## Objective

Second step of the waste measured in chatPNT M168 (`REQUEST_finding_scope.md` Origin; report
cause 2, «Le revisioni allargano la portata invece di stringerla»). In that case three
pre-existing risks first went to the project's defect registry (its R17); a review BLOCK
brought one back (R18), and the answers to the questions that followed closed another «per
tutti i file», extended a purge to every file in every storage and a channel to every tool
(R22); the BLOCK is in chatPNT `audit/reviews/REVIEW_LOG.md` («precondizione BL-220 e BL-221
(R1225) assente»). The capability reached 65 files in its impact map and 30 owner decisions
before code.

Mechanism: `review.md` says how to answer a finding («fix, or justify with evidence») and
what blocks, never how far a fix reaches nor where a deferred defect goes; "Scope-creep
findings" binds the reviewer only. A cold author leaves the change's own files to an existing
defect, defers a one-line fix, and records the rest in the review log or an invented file
(`harness_finding_scope/raw_answers_v1.md`).

## Feature Vision

No feature Vision; serves `vision/project_vision.md` (v9, APPROVED).

- Goal «Scale process cost to risk», Actor *Solo developer* («ceremony proportional to
  risk»): each widening multiplies later rounds. Core Problem (myopia): the residual keeps a
  defect seen and not written.
- Non-Goal "No ceremony ratchet": added, ~30 lines in the shared `review.md`, a per-finding
  `pre-existing` tag, a conditional section and one presentation item; removed, the questions
  and the widening. Stated for the owner's acceptance at design approval.
- Non-Goal 1 (not a work-management system): a residual is the unit's own finding in its own
  analysis; nothing collects, orders, counts or assigns them (cross-unit register: R4, apart).

### Placement against the ruling ledger (before the prose)

MISSING: no row answers «how far does the fix of a pre-existing defect reach». Near r14
(defect fix with purpose, actors, surface unchanged: exempt) — r14 rules whether a fix needs
admission; this rules how far a review-found fix reaches inside an admitted change. Near r33
(spec claim not yet honored, pointer) — r33 marks a claim in `topics/`; this writes a code
defect in the unit's own design document and lists nothing. New row r65:

> | r65 | answers a review finding about a defect that predates the change by what the change does to it: reached by the change's path, data or inputs, the fix covers that path and data, and the same fix for the rest of the product is taken when itself evident, otherwise offered at the design presentation; not reached and evident (cause and fix in hand, no new choice, question or impact analysis), fixed in the unit; not reached and needing analysis, a declared residual — one line, no exploit detail, under `Declared residuals` of the unit's design document (code lens: ANALYSIS; Hybrid: E-ISP), shown at the design presentation, no question before; found after it, in the closure message (code lens: and the MERGE_REVIEW brief; below L3/E3, the reply), where a late wider fix is offered too; the reviewer marks an unreached pre-existing defect at most WARN `pre-existing` | ADMIT | Goal "Scale process cost to risk"; Core Problem (myopia: the defect is written, not lost). Non-Goal 1: a residual is the unit's own finding in its own analysis; nothing lists, orders, counts or assigns residuals. Non-Goal 3: about 30 shared lines, a per-finding tag, a conditional section and one presentation item; removes questions and widening | F-106 (real): chatPNT M168 (REQUEST_finding_scope.md Origin: R17, R18, R22 of that record); replay old text red on C2, C3, C4 (harness_finding_scope/RESULTS.md) | owner: REQUEST_finding_scope.md R2 (Q1 «buon senso», Q2 «At design approval»), R4 (register apart) |

## Use Cases / User Needs

- **UC1 (owner, Solo developer)** — review-found defects around the change become neither
  scope nor questions: the design stays the change's size, nothing found is lost. Names:
  *finding*, *design presentation* — EXISTS (`review.md`); *declared residual* — NEW.

## Functional Spec

- **FS1** — A defect the change reaches (through its own path, data or new inputs) is fixed
  for that path and data; the wider fix is taken when itself evident (FS2's tests), otherwise
  offered at the design presentation.
- **FS2** — A defect the change does not reach, whose cause and fix are in hand with no new
  design choice, question or impact analysis, is fixed in the unit and said in one line.
- **FS3** — Any other pre-existing defect is a declared residual: one line (what, where,
  evidence, never how to exploit it) under `Declared residuals` of the design document,
  listed at the design presentation; no question before. Found later: the closure message
  (code lens: and the `MERGE_REVIEW` brief).
- **FS4** — The reviewer marks an unreached pre-existing defect at most WARN `pre-existing`
  and says whether the change reaches it.
- Acceptance: an author given a round of such findings protects the change's own path and
  data, fixes the evident one, and lists the rest for the design presentation.

## Interface Contract

Surfaces: the doctrine the agent loads; the review verdict; the ANALYSIS; the design
presentation the owner reads.

- **UC1, flow** — reviewer marks each pre-existing finding and whether the change reaches it
  → author applies FS1-FS3 → ANALYSIS `## Declared residuals` → design presentation lists
  residuals and wider fixes offered → owner approves, or pulls one in with a word.
- **Feedback** — the owner sees every deferred defect at approval or, found later, at
  closure; none is silent. Idiom reused: `review.md`'s design presentation; no new stop.

## Capability Ledger

| Capability | Ruling | Where |
|---|---|---|
| Answer a finding (fix or justify) | EXISTS | `review.md` §Receiving |
| Severity contract | EXISTS | `review.md` §Requesting |
| Design presentation to the owner | EXISTS | `review.md` §When a review is due, "The owner approves the design" |
| How far a fix reaches; where a deferred defect goes | MISSING | searched `review.md`, `elicitation.md`, `templates.md`, `rulings.md` (defect, residual, known issue): none; closed by FS1-FS4 |

## Guide check
- No guide covers review findings (`GUIDE_skill_family_changes.md`: copies count once).

## Impact

| Path | Change | Why |
|---|---|---|
| `skills/agentic-sdlc-skill/review.md` | MODIFY §Receiving (FS1-FS3), severity contract (FS4), design presentation, Scope-creep anti-pattern | owning definition, lens-neutral |
| `skills/agentic-sdlc-skill/templates.md` | MODIFY code-lens ANALYSIS template: conditional `## Declared residuals` | FS3's home in the code lens |
| `skills/agentic-sdlc-skill/scripts/test_skill_invariants.py` | MODIFY: one test class, template check only where the code-lens template is present | invariant guard |
| `distributions/*/skills/*/` copies of `review.md` and the test | identical copies; their `templates.md` are per-lens, not edited (the rule names "the unit's design document") | counted once |
| `scripts/shared_manifest.json` (four trees) | regenerated | tool-verified copies |
| `ai_docs/vision/rulings.md` | ADD r65 | placement above |
| `ai_docs/strategic/skill_family_agent_workflows.md` | MODIFY the review bullet | derived document |
| `README.md`, distribution READMEs | checked, not edited | name files, not rules |
| `review.md` "out-of-scope observations become separately recorded findings"; `elicitation.md` §Ask before the write | checked, not edited | such findings are then answered by FS1-FS3; the rule settles the choice, so no doubt is owed |
| `evals/scenarios/design_approved_before_code.md` | checked, not edited | restates the presentation list; its case has no residuals |
| `CHANGELOG.md` + three distribution CHANGELOGs | one line, Unreleased | release notes |
| `ai_docs/solutions/harness_finding_scope/`, `E2E_TEST_`/`MERGE_REVIEW_finding_scope.md` | ADD | probe; closure |

### Preservation constraints

| Id | Symbol | Consumers | Must stay true |
|---|---|---|---|
| P1 | `review.md` §Receiving "fix, or justify with evidence" | every review | every finding still answered one by one |
| P2 | severity contract | every review request | the BLOCK definition is unchanged; the new line only bounds pre-existing findings |
| P3 | ANALYSIS template sections | `sdlc_check.py` section checks | the new section is conditional and required by no check |

## Security and Threat Model

- **T1 — a real security defect is parked as a residual.** FS1: a defect the change reaches
  is fixed on its path as a threat of this design, and can still BLOCK; only unreached
  defects become residuals, each shown to the owner at approval or, if found later, closure.
- **T2 — "evident" stretched to smuggle scope in.** FS2's three tests (no new design choice,
  no question, no new impact analysis); a fix failing any of them is a residual.
- **T3 — residuals forgotten across units.** Declared limit: they live in each ANALYSIS until
  the register of R4 exists; recall searches them.
- **T4 — a residual line discloses an unfixed vulnerability.** The line says what, where and
  evidence, never how to exploit it. No input, credential, network or filesystem surface.

## Action Plan

1. Replay red on old, green on new (done); design review, same reviewer; owner's approval.
2. r65, derived document, distribution copies, manifests, invariant test, battery; closure:
   E2E script, closure review, MERGE_REVIEW, CHANGELOG.

## Test Strategy

- Replay (`harness_finding_scope/`, `CRITERIA.md` C1-C4): red on old, green on new.
- `test_skill_invariants.py` pins FS1-FS4 and, in the code lens only, the template section;
  full battery in all four trees, `check`. FS4 has no replay probe (the fixture hands the
  author findings already marked); the test pins its text.

## Diary

- 2026-11-21 — Opened (R1). Answers R2; register split out (R3, R4). Replay old text: both
  readers red on C2, C3, C4; v2 green. R5 approved; r65, F106 test (red on base), copies.
