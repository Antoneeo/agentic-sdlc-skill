## ai_docs/vision/project_vision.md

A Vision states **the benefit to be obtained while leaving the most degrees of
freedom possible** — it binds nothing that does not obstruct that benefit (the
deletion test, `vision.md` §What-a-Vision-IS). It is *applied* as a **gate**: a
cold reader must be able to rule ACCEPT or REJECT on a proposed change, quoting
one line, without asking anyone anything. Write it against `vision.md` §1–§4 from
the first draft — the properties that make a rule survive a motivated reader are
cheap to apply while writing and expensive to retrofit. `vision.md` §6 is the
blind check that gates promotion to APPROVED.

**No section below is written before the owner interview** (`vision.md` §The owner
interview) and its approved north star. Until then — at bootstrap, or for an owner
not yet reached — the file is this stub, and nothing traces to it:

```markdown
# Project Vision
Status: DRAFT
<!-- STUB: awaiting the owner interview (vision.md §The owner interview). Not a
     Vision: no artifact traces to it. What the agent observed is in strategic/. -->
```

Sections below marked **[gate]** are load-bearing for that ruling; the others are
orientation for humans. Keep the human ones — just know which is which.

```markdown
# Project Vision
Status: DRAFT
<!-- Status: DRAFT (written from the owner interview, NOT yet a gating authority)
     or APPROVED (by <who>, <date>) — only after the user's explicit confirmation
     AND the blind check in vision.md §6. -->

## North Star
<!-- [gate, partly] One or two sentences IN THE OWNER'S WORDS, explicitly approved
     before any other section was written (Gate 1) — cite the approval:
     (approved: REQUEST_[unit].md#R<n>). The BENEFIT to be obtained — what the actor gets, never the
     mechanism, and never by comparison to another product (a comparative
     definition rots silently when the comparison target moves). Concrete enough
     that an obstacle to it is recognizable: that is what makes every Non-Goal
     below derivable and refutable. Also restate here any boundary a ruling
     depends on but that is defined elsewhere: risk tiers, lifecycle states,
     scale levels. Routing the reader to another file breaks the cold-read
     premise. -->
## Core Problem
<!-- Interview question 1: ONE concrete case that today does not get the expected
     result, with its example — never a missing feature. Cite the answer
     (REQUEST_[unit].md#R<n>). Human orientation: carries no gate weight unless
     the admission test names it. -->
## Actors
<!-- [gate] the cast this product serves. One light line per actor:
     **Role** — primary goal; good UX = what a good experience means to them.
     Interview question 3: who receives the benefit, who acts, and who has the
     INITIATIVE — an actor that acts unprompted is named here, or it goes missing.
     The "good UX =" clauses are admissible work, not decoration — say so in the
     admission test. Define each actor ONCE here; use-cases (Standalone) / D-UC
     (Hybrid) reference them by role and never re-describe them (anti-DRY).
     Proportional: a role list, not persona research. -->
## Goals
<!-- [gate — the ACCEPT side] Each with a baseline and headroom, so "advances this"
     has meaning. A goal phrased as an already-true state cannot be advanced.
     Include the recurring legitimate work explicitly (packaging and installation,
     the product's own tests, reducing what the agent must read, one more client) —
     otherwise your own test rejects the maintenance the product needs. -->
## Invariants
<!-- [gate] The promises that outrank everything: what the user is guaranteed, what
     the architecture must always be true of. State each as ONE decision question
     with BOTH branches answered, plus an anti-laundering clause naming the
     re-descriptions you expect. Omit the section if the product has none. -->
## Non-Goals
<!-- [gate — what this does NOT pursue; bans go in the Invariants]
     A Non-Goal bounds SCOPE: it rejects a proposal whose aim is what it names; it
     is not a ban for every reason, never bans a behaviour the product already has
     and never creates an obligation (obligations come from the North Star and the
     Success Signals). A behaviour that must never happen is an Invariant, with its
     provenance. A step inside a Non-Goal's territory that is the best way to a
     Goal is a necessary passage the owner rules (`vision.md` §3).
     PROVENANCE on every rule, at the end of its bullet: (source: owner
     REQUEST_[unit].md#R<n> | higher Vision: "quoted line" | inference confirmed
     REQUEST_[unit].md#R<n>). An unconfirmed author inference is not a rule.
     Derive every rule by the deletion test: remove it — if the benefit is still
     reachable, the rule does not belong (it spends a degree of freedom on
     nothing); if not, keep it and name the obstacle it removes. Constraints
     accumulate as work reveals obstacles — an almost-empty first draft is
     correct, not incomplete.
     Open with a supremacy clause: what these bind (all layers, tiers, paid
     components, future components), and that packaging or naming is irrelevant.
     Each rule: an observable property of the artifact (never intent or a promise),
     a closed enumeration with a closure rule, the near-miss verbs, an IN and an OUT
     example on the same axis, and its exception attached in the same bullet.
     Nothing here that cannot be violated by a proposed change — a rule about this
     document's own prose can never fire, and wastes a slot. -->
## The admission test
<!-- [gate] One sentence naming EXACTLY which sections are positive sources and
     EXACTLY which reject: the Non-Goals (scope) and the Invariants (bans). State what the test does NOT govern (defect
     fixes, performance, maintenance) and give that exemption its own anti-abuse
     clause. State the default for anything unreached, per path. -->
## Success Signals
<!-- [gate] Each checkable against a NAMED artifact or command by someone who was
     not here, with its STARTING VALUE (interview question 4). Not "we are the best" — a file, a command, a battery, and what the
     result must be. -->
## Where the rest lives
<!-- Pointers, so an absence reads as intentional rather than as a gap. Competitive
     positioning goes here as a dated snapshot, never in the Vision body. -->
```
