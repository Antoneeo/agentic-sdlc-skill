---
id: F-112
feature: Surface variants and review-driven fixes
status: COMPLETED
level: L3
start_date: 2026-10-25
domain: code
end_date: 2026-12-06
updated: 2026-12-06
---
# Feature Analysis: Surface variants and review-driven fixes

## Objective

Close four gaps that let a design pass every gate while still incomplete, measured on
chatPNT milestone M155 (increments 2a and 2a bis, 2026-10-24/25; REQUEST R1). Every
gate checked that a document was faithful to the design, the code and the schema;
none required the author to enumerate the set the design had to cover before the
chain started. The four changes (REQUEST R2), re-measured against the doctrine of
release 1.60.0 (REQUEST R5: none of them was closed by F-084..F-111; the replay is
RED on `main` for all five rules):

1. **Variant set** — the Interface Contract states the surface in every combination
   of the conditions the code uses to decide what an actor sees or can do.
2. **Data grounding** — every label and datum the contract (or a mockup inside it)
   shows the actor is EXISTS or declared NEW. Today the grounding buckets cover the
   product names of the use-case text only.
3. **Late capability** — a capability that enters the unit after the Capability
   Ledger is ruled by `architect.md` §4 before it is absorbed. Today the ledger
   catches a reuse *rejected* anywhere in the design (*Off-ledger rejection*), not a
   capability *added* after it.
4. **Review-driven fixes** — a correction that changes behaviour others depend on
   enumerates its dependants first; at the round cap, blockers clustered in one area
   produce a split proposal in the hand-over. Today §Review-driven corrections governs
   who re-reviews a fix, not where the fix lands; §Receiving governs how far a fix for
   a pre-existing defect reaches, not its dependants.

Hybrid: this unit changes the skill only; devPNT's D-IC reviewer checklist is a
separate unit in the devPNT repository (REQUEST R3). Until it lands, a Hybrid
project's D-IC is reviewed by devPNT's checklist without the two new contract
findings (FS1, FS2); the authoring duties reach it through `templates.md`.

## Feature Vision

Vision Gate (APPROVED Vision v11). The four changes improve the correctness of gates
the product already ships — the Interface Contract, the use-case grounding gate, the
architect pass and the review discipline; purpose, actors and surface are unchanged,
so the maintenance exemption applies and the admission test does not run. Benefit
served: the Core Problem, myopia ("it changes what it can see and breaks what it did
not account for"), and the Goal "make divergence from the declared intent visible
*before* implementation".

Disclosure, per Non-Goal:
- **No ceremony ratchet** — each change adds a mandatory element at L3 only (L1/L2
  untouched). Cost: doctrine +772 B `templates.md`, +1,497 B `review.md` (four
  identical copies, counted once), +347 B `architect.md`, +99 B `SKILL.md` ≈ 2.7–2.8 KB
  loaded per L3. Per L3 with an Interface Contract: one variant table for the changed
  elements, and the reviewer re-reads the conditions on those elements to check it.
  Per review-driven behaviour fix: one dependant list. Per two consecutive rounds
  failing in one area: one question. REQUEST R4 accepted ≈ 1.5 KB "re-confirmed after
  the ANALYSIS": the measured figure is ≈ 1.2 KB higher — mostly the reviewer-side
  findings for FS3/FS4 and the bound on FS1 — and is put to the owner at the design
  approval.
- **Not a work-management system** — the split proposal (FS5) is a question about the
  boundary of the one unit the owner opened; it never says which work
  comes next or in what order. Precedent r54: "a split is inside one approved change".
- Each new duty names its source (`vision.md` §8): the owner's words in REQUEST R1/R2
  and the M155 incident record.

## Use Cases / User Needs

- **UC1 — Author agent, drafting an Interface Contract.** Needs to know which
  combinations of role, context and viewport the surface must answer, before the
  contract is approved. Today it enumerates what it remembers (M155: controls × role;
  the blockers sat on width and context). *Benefit: myopia prevention.*
- **UC2 — Reviewer agent, design review.** Needs a finding with a definite object —
  "a cell with no stated behaviour", "a datum in no bucket" — instead of rediscovering
  cells two or three per round. *Benefit: divergence visible before implementation.*
- **UC3 — Owner.** Needs a design that does not change shape after approval because a
  decision silently widened it (M155 R51: notifications pulled in push.js, the service
  worker and server registration), and, when rounds keep failing in one area, the
  right question (split) instead of another round — a duty, not a judgement (M155: the
  split was proposed by judgement only at round 5, past the cap).
  *Benefit: ceremony proportional to risk.*
- **UC4 — Author agent, answering a finding.** Needs to place a fix where its
  dependants are known (M155: the @ → private fix landed in the wrong function).
  *Benefit: myopia prevention.*

Grounding: product names used — Interface Contract, Capability Ledger, architect
pass, round cap, re-anchor, scoped re-review, blast-radius enumeration, Preservation
constraints, use-case grounding buckets — all EXISTS in the skill under these terms.
"Variant set" is NEW, declared here.

## Functional Spec

Observable behaviour of an agent following the revised doctrine:

- **FS1** When an Interface Contract fires, it carries the variant set: every
  condition the code uses to decide what an actor sees or can do of the elements the
  change adds, alters or moves, or of anything containing them, read from the code, and the surface's behaviour stated for every combination.
  Combinations that behave identically are grouped, naming the conditions that do
  not matter for them; combinations that cannot occur are struck with the condition
  that excludes them. A contract with no actor- or context-dependent condition says so
  in one line. A reviewer reports a variant set not read from the code's conditions
  on the changed elements, and a cell
  with no stated behaviour (a general sentence the code contradicts is not a
  statement).
- **FS2** Every kind of datum the contract shows an actor — in its text or in a
  mockup that is part of it — is EXISTS or NEW by the use-case grounding gate's
  buckets; the gate's owning definition names the contract as its second reader. A
  mockup's sample values are illustrative; its kinds of data are not. A kind of datum
  in neither bucket is a finding.
- **FS3** A decision taken after the Capability Ledger was written — in design,
  review or implementation — that adds something the system must be able to do adds
  a Ledger row and is ruled by `architect.md` §4 before it is absorbed; when a split
  condition holds, it leaves the unit, and that is a scope change owed to the owner.
  A reviewer reports a capability added after the Ledger with no row of its own.
- **FS4** A review-driven correction that changes behaviour other parts rely on is
  preceded by the list of what relies on it, by the lens's enumeration duty where it
  defines one (code lens: the blast-radius duty and the Preservation constraints). The
  list goes to the re-reviewer with the correction; without it, the scoped re-review
  reports a finding.
- **FS5** When the blocking findings of two consecutive rounds sit in one area of the
  artifact (one section, surface or requirement) and the re-anchor did not find the
  requirement itself wrong, the next step is a question to the owner — separate that
  area as its own unit — instead of another round. At the cap the question follows the
  cap's hand-over, before the design-approval question, so the hand-over
  `elicitation.md` lists for the cap is unchanged.

Acceptance: the replay fires each rule on the M155 facts with the new text, stays
silent with the old text, and stays silent on its control. BC2 (Test Strategy) is the
behavioural half for FS1 only; FS2–FS5 have the replay alone.

## Interface Contract

Not fired as an actor-facing product surface change: the change is doctrine text read
by the agent through files it already loads — no new file, command, flag or message.
The existing sections it alters are the `templates.md` `## Interface Contract`
comment and the `## Use Cases` gate comment, the `review.md` Interface Contract and
Capability Ledger clauses, a paragraph after the re-anchor rule and
§Review-driven corrections, `architect.md` §4 and the `SKILL.md` Phase-3 Interface
Contract paragraph; each keeps its idiom (owning-definition comment, review finding
list, rule paragraph).

## Capability Ledger

Guide lookup for every row: the router's four guides read by their lines; none is
tagged for these capabilities and none treats the doctrine sections below
(`GUIDE_skill_family_changes.md` read whole: it rules the file count only). The
Component Map has no row for doctrine sections. Instruments: `grep` over
`skills/` and `distributions/`, whole reads of the sections named.

| Capability | Verdict | Component / gap | Evidence |
|---|---|---|---|
| enumerate the cases a surface must answer | INADEQUATE | `templates.md` `## Interface Contract` item 1 | names actors, surfaces and idioms; no duty to derive the conditions from code, no per-combination behaviour. Consumers: `review.md` IC clause, `SKILL.md` Phase 3 paragraph |
| ground what an artifact shows | INADEQUATE | `templates.md` `## Use Cases / User Needs` grounding gate (owning definition) | buckets apply to product names in use-case text only; data shown by a contract are outside it (M155 R52). Cited by `SKILL.md` and the Functional Spec comment |
| decide a unit of change | INADEQUATE | `architect.md` §4 | runs inside the architect pass only; §2 catches a reuse rejected later, not a capability added later (M155 R51) |
| enumerate consumers | EXISTS | `SKILL.md` "Blast-radius enumeration is an authoring duty" + `templates.md` `### Preservation constraints` | stated for the Impact; this unit cites it from §Review-driven corrections, no new mechanism |
| stop a run of failing rounds | INADEQUATE | `review.md` "Rounds are capped at 3" + "Re-anchor at the second FAIL" | the cap surfaces the findings; the re-anchor asks whether the requirement is wrong; neither asks whether the failing area should leave the unit |

No MISSING capability; no Component Map row changes (doctrine sections, not
components).

## Guide check

- CURRENT guide covering what this touches: `GUIDE_skill_family_changes.md` — the
  `review.md` change is copied identically into four distributions and counts once.
- High-complexity component understood here that no guide covers: no.

## Impact

| Path | Change | Serves |
|---|---|---|
| `skills/agentic-sdlc-skill/templates.md` | `## Interface Contract` comment: item 1 gains the variant set (FS1); item 4 gains data grounding (FS2). `## Use Cases` gate comment names the contract as the buckets' second reader (FS2) | UC1, UC2 |
| `skills/agentic-sdlc-skill/review.md` | IC clause: two findings (FS1, FS2). Capability Ledger clause: late capability with no row (FS3). New paragraph after the re-anchor: split question (FS5). §Review-driven corrections: "ONLY the correction" clause amended, dependants paragraph (FS4) | UC2, UC3, UC4 |
| `distributions/{kb-agentic-skill,mkt-agentic-sdlc,course-creator}/skills/*/review.md` | identical copy | same |
| `skills/agentic-sdlc-skill/architect.md` | §4: re-run for a capability that enters after the Ledger (FS3) | UC3 |
| `skills/agentic-sdlc-skill/SKILL.md` | Phase-3 Interface Contract paragraph: one clause naming the variant set | UC1 |
| `skills/agentic-sdlc-skill/scripts/test_skill_invariants.py` + its three distribution copies (shared file) | F-112 pins: each rule's anchor in its home section; pins on `templates.md`, `architect.md` and `SKILL.md` skip where the lens has no such section (pattern of `test_code_lens_template_has_no_residual_section`) | Test Strategy |
| `scripts/shared_manifest.json` ×4 | regenerated by `shared_files.py --update` (review.md, test_skill_invariants.py) | — |
| `ai_docs/solutions/harness_surface_variants/` | replay, incident snapshot, BC1/BC2 | Test Strategy |
| `CHANGELOG.md` ×4 | entry at release time (`GUIDE_release.md`) | — |

Exact text: `harness_surface_variants/PROPOSED_TEXT.md`.

Blast radius. The two IC findings sit inside the `review.md` clause and inherit its
scope ("fires only in the lens whose template defines the section"): course-creator's
`templates.md` has an `## Interface Contract` heading with a one-line placeholder and
no owning comment, unchanged here, so the variant set reaches the code lens only. The
FS3–FS5 additions to `review.md` are lens-neutral by wording ("its own unit", "the
lens's enumeration duty where it defines one"; code-lens pointers in parentheses): in
kb/mkt/course, which define no enumeration duty, FS4 asks for the list without naming
a tool. `elicitation.md` (×4) lists the cap's hand-over as "the artifact plus the open
findings"; FS5 leaves that list as it is — its question follows the hand-over as a
separate question, exactly as the design-approval question already does
(`review.md` §When a review is due) — so no `elicitation.md` copy changes.

### Preservation constraints

| Anchor | Consumers (grep over `skills/agentic-sdlc-skill/scripts/test_*.py`) | Must stay true |
|---|---|---|
| "Rounds are capped" | `test_skill_invariants.py` — independence ladder ends at it; `test_review_re_anchors_at_the_second_fail_of_one_class` | phrase and cap paragraph kept; FS5 is a new paragraph after the re-anchor one, so that paragraph (read to its `\n\n`) is unchanged |
| "### Review-driven corrections" | `F105_ReviewerResumed` (anchors to the next H2) | every F-105 anchor sentence kept; FS4 amends one parenthesis and adds a last paragraph |
| "## 4. Decide the unit of change" | architect-pass ordering test | heading and order kept |
| "## Interface Contract" (templates, SKILL, review) | F-032 pins (presence, order vs Capability Ledger/Impact), `test_constraints.py` | heading, order and "Interface Contract before the Impact" kept |
| shared `review.md`, `test_skill_invariants.py` | `shared_files.py` identity check, `test_drift` | four copies byte-identical, manifests regenerated |

`data_at_rest_populations`: triggers evaluated — read/write-time move, no-migration
constraint, new type for stored data, retired redact/filter function — none fires.
Existing analyses written under the old text keep their contracts; the new findings
apply to artifacts reviewed from the release on.

## Security and Threat Model

No security-sensitive area is touched (no parsing, auth, crypto, network, personal
data or filesystem code).

- **T1 — combinatorial theater.** The variant set grows as a product of conditions
  and becomes a form filled for its own sake. Mitigated by construction in FS1:
  identical cells grouped with the conditions that do not matter, impossible cells
  struck, and only the conditions on the elements the change adds, alters or moves
  and their containers — not every condition of the page.
- **T2 — endless rounds on cells.** Bounded by the existing cap of 3; FS5 turns two
  consecutive rounds failing in one area into a split question.
- **T3 — incident data in a public repository.** The harness quotes M155 records
  (owner name removed, as on 2026-10-25); BC2 reads chatPNT's code from the owner's
  checkout at run time and copies none of it here.

## Action Plan

1. Harness: incident snapshot, `replay.py` (RED on `main`, shown 2026-12-06), BC1,
   BC2 baseline and candidate.
2. Edit `templates.md`, `review.md`, `architect.md`, `SKILL.md`; add the F-112 pins;
   copy `review.md` and `test_skill_invariants.py` to the three distributions and run
   `shared_files.py --update` in each tree.
3. Replay green on the new doctrine, controls silent; battery green.
4. Closure: E2E script, closure review, merge brief, `index`, `check`.

## Test Strategy

- `harness_surface_variants/replay.py --doctrine DIR`: one rule per FS, each an anchor
  in the doctrine AND a fact measured on the M155 snapshot, with a control built to
  make it silent. RED on `main` (2026-12-06, all five); GREEN on a scratch copy of the
  doctrine with `PROPOSED_TEXT.md` applied (2026-12-06), to be shown again on the
  implemented tree. FS5's limit, stated: in M155 two consecutive rounds first fail in
  one area at r4–r5, where the split was proposed by judgement anyway; the rule makes
  that judgement a duty, it would not have fired earlier there.
- Battery `python -m unittest discover -s scripts -p "test_*.py"` from
  `skills/agentic-sdlc-skill`, with the F-112 pins and the shared-files identity check.
- `BEHAVIOR_CASES.md` — the behavioural half for FS1, for the outcome R1 asks about
  (why M155 needed so much rework): a cold author writes the Interface Contract once with
  `main`'s template comment and once with this branch's. BC1 (41-line synthetic
  surface) did not discriminate: the baseline author found every cell unprompted.
  BC2 repeats it on the real surface M155 redesigned (chatPNT `19c83180`, ~5,800
  lines), cells D1–D3 fixed before the runs: baseline RED (Studio cell unstated,
  its guard quoted), candidate GREEN (all three in a cell table). One run each,
  graded by the author against cells fixed beforehand — direction, not rate; D2 is
  the only cell that separates them. The candidate text BC2 ran had no bound to the
  changed elements; D1–D3 all sit on the changed rail, so the
  bound does not change what BC2 graded. The contracts stay in scratch (they quote the
  owner's code, T3); a reviewer re-runs BC2 from the commit named.

## Diary / Current State

- 2026-10-25 — Opened (R1, R2). Scope: skill only (R3). Cost accepted (R4). M155
  evidence read in chatPNT: the §7 coverage matrix enumerated controls × role; the 2a
  bis blockers sat on width and context cells. BC1 baseline: red by the letter, not
  discriminating.
- 2026-12-06 — Resumed (R5). Re-measured against 1.60.0: replay RED on `main` for all
  five rules. FS4 cites the Preservation constraints added since; FS3 distinguished from the
  *Off-ledger rejection* rule. Fixture templates rebased on the current comment. Cost
  re-measured at ≈ 2.0 KB (R4: ≈ 1.5 KB) before the review.
- 2026-12-06 — BC2 at the real scale: baseline RED on D2, candidate GREEN on D1–D3.
- 2026-12-06 — Design reviewed (REVIEW_LOG); proposed text v2. Cost ≈ 2.7–2.8 KB.
- 2026-12-06 — Design approved (R6). Unit renumbered F-112: F-083 was taken by
  `ANALYSIS_kb_import_ruling.md` while this unit was parked; branch
  `claude/f112-surface-variants`. Doctrine applied; replay GREEN on the tree.
- 2026-12-06 — Closed. Closure review PASS (round 1 with 3 WARN, corrected; round 2 PASS). Replay GREEN, four batteries green, `check` CLEAN. E2E script `E2E_TEST_surface_variants.md`, merge brief `MERGE_REVIEW_surface_variants.md`. Residual: devPNT's D-IC checklist (R3, separate unit).
- 2026-12-06 — E2E on published 1.61.0 / kb 1.43.0: S1–S6 and R1–R3 PASS (fresh mid-tier agents, fixture `harness_surface_variants/e2e_project/`).
