# F-112 proposed doctrine text (v2, after design review round 1)

The exact wording the ANALYSIS Impact applies. Insertions, plus one amended clause
(marked). Every pinned phrase stays.

## `templates.md` — `## Use Cases / User Needs` comment (owning definition of the gate)

After "M-VISION (Hybrid). A use-case serving no stated benefit is drift, not a need.":

> The Interface Contract also applies check 1's EXISTS / NEW buckets, to the kinds
> of data it shows an actor (its item 4).

## `templates.md` — `## Interface Contract` comment

Verbatim in `fixture/ic_template_candidate.md` (diff against
`fixture/ic_template_main.md`).

Item 1, after "…navigation).":

> The variant set — every condition the code uses to decide what an actor sees
> or can do of the elements this change adds, alters or moves, or of anything
> containing them (role, context, breakpoint class, flag), read from the code,
> not memory. Each combination is a cell: state what the actor gets; group alike
> cells naming the condition that does not matter; strike impossible ones naming
> what excludes them. None → one line.

Item 4, after "…Left implicit, the interface breaks.":

> Every kind of datum shown — here or in a mockup in the contract — is EXISTS or
> NEW by the ## Use Cases gate's buckets; a mockup's sample values are
> illustrative, its kinds of data are not.

## `review.md` — Interface Contract clause

After "a contracted flow the `## Test Strategy` does not cover;":

> **a variant set not read from the code's conditions on the changed elements, or a
> cell with no stated behaviour** (a general sentence the code contradicts is not a
> statement); **a kind of datum in no bucket** — shown to an actor, not held by the
> system and not declared NEW;

## `review.md` — Capability Ledger clause

After "…is how a duplicate of the existing codebase gets designed.":

> A capability the design's revisions, its review rounds or the diff add after the
> Ledger was written, with no row of its own, is a finding (code lens:
> `architect.md` §4).

## `review.md` — new paragraph after "**Re-anchor at the second FAIL of the same class.**…"

> **Propose a split when one area keeps failing.** When the blocking findings of two
> consecutive rounds sit in one area of the artifact — one section, surface or
> requirement — and the re-anchor above did not find the requirement itself wrong,
> the next step is a question to the owner: separate that area as its own unit
> (code lens: `architect.md` §4 rules whether it can stand alone), instead of
> another round on it. At the cap it follows the cap's hand-over as its own
> question, before the design-approval question.

## `review.md` — §Review-driven corrections

Amended clause (first paragraph): "ONLY the correction (the fix diff/range for code,
the amended sections for a document)" becomes:

> ONLY the correction (the fix diff/range for code, the amended sections for a
> document, and its dependants where the last paragraph of this section requires
> them)

New last paragraph of the section:

> A correction that changes behaviour other parts rely on — a function's result, a
> shared section's rule, a contracted surface — is new design: before writing it,
> list what relies on it, by the lens's enumeration duty where it defines one (code
> lens: `SKILL.md`'s blast-radius paragraph and the Impact's `### Preservation
> constraints`). The list goes to the re-reviewer with the correction; such a
> correction handed over without it is a finding of the scoped re-review.

## `architect.md` — §4, after "it never decides whether the component exists."

> The rule runs again for a capability that enters the unit after the Ledger was
> written — a decision taken in design, review or implementation that adds something
> the system must be able to do: add its Ledger row and rule it here before
> absorbing it. When a split condition holds, it leaves this unit, and that is a
> scope change owed to the user.

## `SKILL.md` — Phase 3, "Interface Contract before the Impact", after "(a new idiom is a declared decision, never an unmarked invention)"

> , and it answers every cell of the surface's variant set (owning definition: the
> template's item 1)

## Copies

`review.md` and `scripts/test_skill_invariants.py` are shared: copied byte-identical
into `distributions/kb-agentic-skill`, `distributions/mkt-agentic-sdlc` and
`distributions/course-creator`, and each tree's `scripts/shared_manifest.json` is
regenerated with `shared_files.py --update`.
