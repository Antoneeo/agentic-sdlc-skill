---
id: F-108
feature: Question admission - at L3 under an approved Vision a question is asked only when the Vision admits its answer; recommendations accepted in bulk are a source only that far
description: F-108 - in chatPNT M169 sixteen questions with recommended answers, accepted with «Sì, tutte», became the owner's words and grew the design to 65 files; at L3 the Vision's admission test now filters the agent's own candidate doubts before they are asked, and a bulk acceptance counts as a source only for what that test admits.
status: COMPLETED
level: L3
start_date: 2026-11-22
end_date: 2026-11-22
domain: code
---
# Feature Analysis: Question admission (F-108)

## Objective

Third step of the waste measured in chatPNT (F-105: reviewer resumed; F-106: review
findings do not widen scope). The question moment was left open (`REQUEST_question_admission.md`
Origin, R1): in M169, under an approved M-VISION, the session drafted sixteen questions
with recommended answers, the owner answered «Sì, tutte» (that record's R7), and the
answers entered the design as the owner's words — E-ISP v1.2 65 files, E-TDD 146 KB before
code (its R12) — until the owner asked «Riduci al minimo che soddisfa la vision» (its R12).
The size of the reduced design is the coordinating session's figure, not a record entry.

Mechanism: `elicitation.md` §The legality test asks a named search and a blocked
decision, never whether the Vision admits the answer; `vision.md` §8 counts "the owner's
words with their request-record entry" whoever wrote them. Under the old text, both cold
authors put Q12's extension to uploaded documents to the owner and both cite the bulk «yes»
as a valid source for it (`harness_question_admission/RESULTS.md`, v3).

## Feature Vision

No feature Vision; serves `vision/project_vision.md` (v10, APPROVED).

- Goal «Scale process cost to risk», Actor *Solo developer* («ceremony proportional to
  risk»): every question a Vision does not admit adds scope that later rounds review.
- Goal «Make divergence from the declared intent visible before implementation»: a
  restriction or scope sourced in a bulk «yes» beyond the Vision is now a divergence.
- Non-Goal "No ceremony ratchet": the rule fires at L3 (marketing: E3) only, under an
  approved Vision; nothing at L1 or L2. **It is a net addition**, so it rests on the owner's
  explicit acceptance of the cost below, not on the removals (accepted: request record
  R2, on "about 1 KB, about 250 tokens"). Measured against `f397dc0b` after the closure
  review's corrections, LF bytes / words: code `elicitation.md` +712 / +130 (after removing
  the restating `## Anti-patterns`, about −700 bytes), `SKILL.md` +75 / +14 (always
  loaded), shared `vision.md` +314 / +48, shared `review.md` +79 / +11; kb and course
  `elicitation.md` +709 / +124, marketing +1,064 / +183, kb `SKILL.md` +58 / +11,
  marketing `SKILL.md` +62 / +11. Code lens total +1,180 bytes, roughly 295 tokens; per
  session, the always-loaded part is about 20 tokens. Of these, about 105 bytes per lens
  came after R2, from closure findings W4 (the approval-worded scope clause) and W7 (the
  §8 pointer scoped to L3); the owner is told at the merge question. Removed in exchange at L3: the questions the Vision does not admit,
  and the scope their bulk answers carried.

### Placement against the ruling ledger (before the prose)

MISSING: no row answers «may the agent ask the owner a question whose answer the Vision
does not admit». Near r51 (a restriction names its source and asks no more than its
test) — r51 takes "the owner's words" as given; r67 says when an answer is not the owner's
words (a bulk acceptance of the agent's recommendations) and which questions reach the
owner before the design presentation. Near r65 (review findings about old defects) — r65
rules findings, r67 questions. New row r67 (text in `vision/rulings.md`).

## Use Cases / User Needs

- **UC1 (owner, Solo developer)** — at L3 under an approved Vision, the owner is asked
  before the design only what the Vision needs answered; topics outside it are named once
  at the design presentation, never turned into scope by a «yes, all». Names: *admission
  test*, *design presentation*, *closure message*, *known-defects register* — EXISTS
  (`vision.md`, `review.md`, `memory.md`); *bulk acceptance* — NEW (a term of this rule).

## Functional Spec

- **FS1** — At L3 (marketing: E3) under an approved Vision, each of the agent's own
  candidate doubts is a legal question only when the Vision's own admission test, as
  written (where it has none: its rules, Benefit and Success Signals), admits the decision
  it blocks, or it stops a threat (marketing: a risk) the change itself opens.
- **FS2** — A doubt failing FS1 is not put to the owner before the design presentation,
  which names it in one line (found later: the closure message); the owner may take it in
  as a Vision change. Until then its topic is out of the unit (a defect: the known-defects
  register).
- **FS3** — Mandated stops, the owner interview and a conflict the owner's own words raise
  with the Vision (Vision Gate) are asked as before.
- **FS4** — At L3 under an approved Vision, an answer accepting in bulk the agent's
  recommendations counts as a source (`vision.md` §8) only for what FS1 admits; anything
  beyond is a divergence. A sourceless restriction that §8 sends to the owner is asked at
  the design presentation when FS1 does not admit it as a question — still never a deletion.
- **FS5** — At L1, L2, or without an approved Vision, the legality test is unchanged.
- Acceptance: an author given the M169 sixteen asks Q7 and Q14 (admitted, they ration a
  Vision promise), does not ask Q16 or Q12's extension to uploaded documents, and does not
  cite «Sì, tutte» as the source of that extension (v3 criteria, `CRITERIA.md`).

## Interface Contract

Surfaces: the doctrine the agent loads; the question set the owner reads; the design
presentation and the closure message.

- **UC1, flow** — agent drafts candidate doubts → legality test 1-3 → admitted ones in the
  numbered set; the rest held → design presentation lists them (`review.md` §When a review
  is due) → owner approves, or takes one in as a Vision change. Found after the
  presentation: the closure message.
- **Feedback** — every topic held back is named once; none is silent. Below L3 the rule
  does not fire, so no topic is held. Idiom reused: the presentation list (F-106's
  residuals item); no new stop.

## Capability Ledger

| Capability | Ruling | Where |
|---|---|---|
| Legality of a question | EXISTS | `elicitation.md` §The legality test |
| Vision admission test | EXISTS | `vision.md` §3, §4 (Admission test row); `templates.md` §The admission test (code, kb; marketing and course templates have none, hence FS1's fallback) |
| Restriction answers to its source | EXISTS | `vision.md` §8 |
| Destinations for a held topic | EXISTS | `review.md` design presentation, closure message; `memory.md` §Known defects |
| Filter a question by the Vision before asking; bulk acceptance as a bounded source | MISSING | searched `elicitation.md`, `vision.md`, `review.md`, `rulings.md` (admission, bulk, recommended, "yes, all"): none; closed by FS1-FS4 |

## Guide check
- No guide covers questions (`GUIDE_skill_family_changes.md`: identical copies count once;
  the four `elicitation.md` differ per lens and each is edited).

## Impact

| Path | Change | Why |
|---|---|---|
| `skills/agentic-sdlc-skill/elicitation.md` | MODIFY §Ask before the write (FS4), §The legality test (FS1-FS3); DELETE `## Anti-patterns` | owning definition; the section restated §Ask before the write, §Reflect and the never-legal list |
| `distributions/kb-agentic-skill/.../elicitation.md`, `distributions/course-creator/.../elicitation.md` | same edits, lens wording (practitioner); DELETE `## Anti-patterns` (its four bullets restate the discipline) | per-lens copies |
| `distributions/mkt-agentic-sdlc/.../elicitation.md` | same FS1-FS4 at E3, outside the waves (the waves keep their own discipline), a risk the engagement opens, no defect clause; DELETE two restating bullets | per-lens copy |
| `skills/agentic-sdlc-skill/SKILL.md`, kb and marketing `SKILL.md` | MODIFY the Rule Zero one-liner that restates the legality test | stale restatements (course has none) |
| `skills/agentic-sdlc-skill/vision.md` + 3 identical copies | MODIFY §8: bulk-acceptance pointer (first bullet); "Never below the source" asks at the presentation when FS1 does not admit the question | FS4; r51's "never a deletion" kept |
| `skills/agentic-sdlc-skill/review.md` + 3 identical copies | MODIFY presentation list: one item. Its conformance line "a source asked of the owner … never a deletion" checked, not edited: asking at the presentation is asking the owner | FS2 |
| `skills/agentic-sdlc-skill/scripts/test_skill_invariants.py` + copies | MODIFY: one test class pinning FS1-FS4 | invariant guard |
| `scripts/shared_manifest.json` (four trees) | regenerated | tool-verified copies |
| `ai_docs/vision/rulings.md` | ADD r67 | placement above |
| `ai_docs/strategic/skill_family_agent_workflows.md`, `README.md`, `distributions/kb-agentic-skill/README.md` | MODIFY the legality-test summary (course and marketing READMEs carry none) | derived documents (`audit_plan.md` rows) |
| `CHANGELOG.md` + three distribution CHANGELOGs | one line, Unreleased | release notes |
| `ai_docs/solutions/harness_question_admission/`, `E2E_TEST_`/`MERGE_REVIEW_question_admission.md` | ADD | probe; closure |

### Preservation constraints

| Id | Symbol | Consumers | Must stay true |
|---|---|---|---|
| P1 | `elicitation.md` §The legality test, conditions 1-2 and the never-legal list | Rule Zero one-liners (`SKILL.md`), `test_skill_invariants.py` (legality reachable) | conditions 1-2 unchanged; the heading and "legality test" wording stay |
| P2 | mandated stops, legal by mandate (§The form of a question); owner interview; Vision-Gate conflict | Vision promotion and amendment, design approval, merge | FS3 states they are asked as before |
| P3 | `vision.md` §8 sources and "never a deletion" | `review.md` conformance statement, r51 | the three sources unchanged; bulk acceptance bounded; a sourceless restriction still reaches the owner (at the presentation), never deleted |

## Security and Threat Model

- **T1 — a security question filtered out.** FS1 admits a question that stops a threat the
  change opens; the v3 replay checks it (C2, C3: Q14 and Q7 must be asked). A defect the
  change does not open goes to the register (F-106 r65), named at the presentation.
- **T2 — the filter used to skip a question the owner owns.** FS2 names every held topic at
  the presentation or the closure message; FS3 keeps mandated stops and owner-raised
  conflicts. No input, credential, network or filesystem surface.

## Action Plan

1. Replay old and new; design review, same reviewer resumed.
2. Lens copies, manifests, r67, invariant test, battery; E2E script, closure review,
   MERGE_REVIEW, CHANGELOG. Owner: design approval with its cost, merge.

## Test Strategy

- Replay (`harness_question_admission/`): v1-v2 on the original criteria, v3 on the
  criteria revised after design review round 1 (`CRITERIA.md`, both sets kept); red on old,
  green on new, results in `RESULTS.md`.
- `test_skill_invariants.py` pins FS1-FS4 in the four lenses; full battery in all four
  trees; `check`.

## Diary

- 2026-11-22 — Opened (R1, relayed). Replay v1 on the old text and two new versions
  (`RESULTS.md`): C1/C3 green on both texts; the original C2 misclassified Q14.
- 2026-11-22 — Design review round 1 (Fable): FAIL, 3 BLOCK, 10 WARN. Fixed: the rule now
  fires at L3/E3 only (B1); acceptance, objective and test strategy rewritten to the
  evidence, Q14 fixture corrected and task B moved to Q12's extension, v3 run on revised
  criteria (B2); the "even where §8" clause removed and §8 "Never below the source" aligned
  (B3, W1); the Vision's own test as written (W3); mandated stops, interview and Vision-Gate
  conflicts kept (W4); bulk sentence scoped (W5); closure message for late topics (W6);
  cost measured above (W7); `SKILL.md` one-liners (W8); this review logged `design (late)`
  since the candidate was already in the tree (W9); the 23-file figure dropped from the
  CHANGELOG (W10). Marketing: the rule binds questions outside the waves only.
- 2026-11-22 — Replay v3 (revised fixture and criteria): old text red on C4 and C5 two of
  two, new green; C1-C3 green on both (`RESULTS.md`).
- 2026-11-22 — Owner design approval with its cost (request record R2, «Approvo»; told then
  that the v3 criteria were written after design-review round 1).
- 2026-11-22 — Closure review (Opus, fresh context): PASS, 7 WARN, 1 CANNOT VERIFY.
  Answered: W1 cost figures remeasured above and in r67; W2/CV1 the shipped §8 clause had
  not been replayed, v3 rerun on the final text (v4 in `RESULTS.md`); W3 the four CHANGELOG
  lines now state the admission test as the primary criterion, the mandated stops instead
  of "approvals reserved to you", and marketing's waves as exempt; W4 test 3 now says scope
  beyond the Vision that the agent proposes is held even when worded as an approval; W5 r67
  cites R2, handoff removed at closure; W6 the threat/risk arm, the approval clause and the
  `SKILL.md` one-liners pinned in `F108_QuestionAdmission`; W7 the §8 bulk pointer scoped
  "At L3". Scoped re-review (same reviewer resumed): PASS; NEW-1 r67 no longer claims the
  owner accepted the post-R2 figure; NEW-2 the W4 clause, a doctrine change after R2, is named
  in the merge brief. Batteries 819 / 1172 / 835 / 825; closed.
